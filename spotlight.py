import sys
import os
import ctypes
from pynput import keyboard as pkeyboard, mouse as pmouse
from PySide6.QtWidgets import QApplication, QWidget, QSystemTrayIcon, QMenu
from PySide6.QtGui import QIcon, QPixmap, QPainter, QColor, QBrush, QPen, QCursor
from PySide6.QtCore import Qt, QTimer, QRect

# ── Config ───────────────────────────────────────────────────────────────────
RADIUS      = 50    # radio inicial del spotlight en píxeles
RADIUS_MIN  = 20    # radio mínimo
RADIUS_MAX  = 400   # radio máximo
RADIUS_STEP = 10    # cuánto cambia por cada tick del scroll
DIM_ALPHA   = 190   # oscuridad del overlay  (0 = invisible, 255 = sólido)
UPDATE_MS   = 16    # intervalo de repintado (~60 fps)
# ─────────────────────────────────────────────────────────────────────────────


def _icon_path(filename):
    """Resuelve la ruta del ícono tanto en desarrollo como en el exe de PyInstaller."""
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, filename)


def _make_tray_icon():
    path = _icon_path(os.path.join('icon', 'icon.png'))
    if os.path.exists(path):
        return QIcon(path)
    # fallback si no existe el archivo
    px = QPixmap(64, 64)
    px.fill(Qt.GlobalColor.transparent)
    p = QPainter(px)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setBrush(QBrush(QColor(40, 40, 40, 230)))
    p.setPen(QPen(QColor('white'), 4))
    p.drawEllipse(2, 2, 60, 60)
    p.setBrush(QBrush(QColor('white')))
    p.setPen(Qt.PenStyle.NoPen)
    p.drawEllipse(22, 22, 20, 20)
    p.end()
    return QIcon(px)


def _desktop_geometry():
    screens = QApplication.screens()
    if not screens:
        return QApplication.primaryScreen().geometry()

    geometry = QRect(screens[0].geometry())
    for screen in screens[1:]:
        geometry = geometry.united(screen.geometry())
    return geometry


class Overlay(QWidget):
    def __init__(self):
        super().__init__()
        self.radius = RADIUS
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.refresh_geometry()
        self._make_clickthrough()

    def refresh_geometry(self):
        geometry = _desktop_geometry()
        if self.geometry() != geometry:
            self.setGeometry(geometry)

    def _make_clickthrough(self):
        hwnd = int(self.winId())
        GWL_EXSTYLE       = -20
        WS_EX_LAYERED     = 0x00080000
        WS_EX_TRANSPARENT = 0x00000020
        style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        ctypes.windll.user32.SetWindowLongW(
            hwnd, GWL_EXSTYLE, style | WS_EX_LAYERED | WS_EX_TRANSPARENT
        )

    def paintEvent(self, _):
        pos = self.mapFromGlobal(QCursor.pos())
        r   = self.radius
        p   = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        p.fillRect(self.rect(), QColor(0, 0, 0, DIM_ALPHA))
        p.setCompositionMode(QPainter.CompositionMode.CompositionMode_Clear)
        p.setBrush(QBrush(Qt.GlobalColor.transparent))
        p.setPen(Qt.PenStyle.NoPen)
        p.drawEllipse(pos, r, r)
        p.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
        p.setBrush(Qt.BrushStyle.NoBrush)
        p.setPen(QPen(QColor('white'), 2))
        p.drawEllipse(pos, r, r)
        p.end()


def main():
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    overlay  = Overlay()
    active   = [False]   # estado real del overlay (más confiable que isVisible())
    esc_flag = [False]
    mods     = {'alt': False}

    HWND_TOPMOST   = -1
    SWP_NOMOVE     = 0x0002
    SWP_NOSIZE     = 0x0001
    SWP_NOACTIVATE = 0x0010

    def force_topmost():
        ctypes.windll.user32.SetWindowPos(
            int(overlay.winId()), HWND_TOPMOST,
            0, 0, 0, 0,
            SWP_NOMOVE | SWP_NOSIZE | SWP_NOACTIVATE
        )

    def activate():
        active[0] = True
        overlay.refresh_geometry()
        overlay.show()
        timer.start(UPDATE_MS)

    def deactivate():
        active[0] = False
        overlay.hide()
        timer.stop()

    def tick():
        if esc_flag[0]:
            esc_flag[0] = False
            deactivate()
            return
        overlay.refresh_geometry()
        force_topmost()
        overlay.update()

    timer = QTimer()
    timer.timeout.connect(tick)

    # ── teclado: solo Esc y Alt para el scroll ───────────────────────────────

    def on_key_press(key):
        if key in (pkeyboard.Key.alt_l, pkeyboard.Key.alt_r, pkeyboard.Key.alt):
            mods['alt'] = True
        if key == pkeyboard.Key.esc and active[0]:
            esc_flag[0] = True

    def on_key_release(key):
        if key in (pkeyboard.Key.alt_l, pkeyboard.Key.alt_r, pkeyboard.Key.alt):
            mods['alt'] = False

    kb = pkeyboard.Listener(on_press=on_key_press, on_release=on_key_release)
    kb.daemon = True
    kb.start()

    # ── scroll: Alt para cambiar tamaño ──────────────────────────────────────

    def on_scroll(x, y, dx, dy):
        if mods['alt'] and active[0]:
            overlay.radius = max(RADIUS_MIN, min(RADIUS_MAX,
                                 overlay.radius + int(dy * RADIUS_STEP)))

    ml = pmouse.Listener(on_scroll=on_scroll)
    ml.daemon = True
    ml.start()

    # ── system tray ──────────────────────────────────────────────────────────

    ico_path = _icon_path('spotlight.ico')
    if os.path.exists(ico_path):
        app.setWindowIcon(QIcon(ico_path))

    tray = QSystemTrayIcon(_make_tray_icon(), app)
    tray.setToolTip('Spotlight')

    menu = QMenu()
    menu.addAction('Salir', app.quit)
    tray.setContextMenu(menu)

    def on_tray_click(reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            if active[0]:
                deactivate()
            else:
                activate()

    tray.activated.connect(on_tray_click)
    tray.show()

    sys.exit(app.exec())


if __name__ == '__main__':
    main()
