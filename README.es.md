# Spotlight

<p align="center">
  <img src="icon/icon.png" width="120" alt="Spotlight icono"/>
</p>

> **Spotlight de pantalla ligero para Windows. Sin bloatware, sin recolección de datos.**

🌐 [spotlight-pi-gold.vercel.app/es](https://spotlight-pi-gold.vercel.app/es) &nbsp;·&nbsp; 🇬🇧 [Read in English](README.md)

---

## ¿Qué es?

Spotlight es una herramienta minimalista que oscurece tu pantalla y resalta el área alrededor de tu cursor — útil para presentaciones, grabaciones de pantalla o simplemente para enfocarte en una zona específica.

Vive discretamente en la bandeja del sistema y solo corre cuando lo necesitas.

## ¿Por qué Spotlight?

Spotlight está construido alrededor de dos ideas:

- **Ligero** — un único ejecutable pequeño que solo corre cuando lo abres. Sin servicio en segundo plano, sin auto-inicio, sin extras incluidos.
- **Privado** — 100% offline. Sin solicitudes de red, sin telemetría, sin cuenta, sin inicio de sesión.

**Tus datos se quedan en tu máquina. Siempre.**

## Características

- 🔦 Efecto spotlight suave que sigue tu cursor
- 🖱️ Cambia el tamaño del círculo al vuelo con `Alt + Scroll`
- ⌨️ Presiona `Esc` para desactivar al instante
- 🗂️ Vive en la bandeja del sistema — solo corre cuando lo abres
- 🪶 Consumo mínimo de recursos

## Controles

| Acción                   | Cómo                                 |
| ------------------------ | ------------------------------------ |
| Activar / desactivar     | Clic izquierdo en el ícono de la bandeja |
| Desactivar               | `Esc`                                |
| Cambiar tamaño           | `Alt + Scroll`                       |
| Cerrar                   | Clic derecho → Salir                |

## Instalación

### Opción A — Descarga el ejecutable (recomendado)

No requiere Python. Solo descarga y ejecuta.

1. Ve a la página de [Releases](../../releases)
2. Descarga `Spotlight.exe` del último release
3. Doble clic en `Spotlight.exe` — aparecerá un ícono en la bandeja del sistema (puede que tengas que hacer clic en la flecha `^` de la barra de tareas para encontrarlo)
4. Clic izquierdo en el ícono para activar / desactivar el spotlight

<p align="center">
  <img src="docs/tray.es.png" alt="Doble clic en Spotlight.exe, clic en el ícono de la bandeja y Salir para cerrar" width="520"/>
</p>

### Opción B — Ejecutar desde el código fuente

Para desarrolladores o usuarios que prefieren correr el script de Python directamente.

**Requisitos:** Windows 10 / 11 · Python 3.10+

```bash
pip install -r requirements.txt
python spotlight.py
```

**Compilar el ejecutable tú mismo:**

```bash
pip install -r requirements-dev.txt
python create_icon.py
pyinstaller --noconsole --onefile --name Spotlight --icon=spotlight.ico --add-data "icon;icon" spotlight.py
# resultado: dist/Spotlight.exe
```

## Configuración

Abre `spotlight.py` y edita la sección de configuración al inicio del archivo:

```python
RADIUS      = 50    # radio inicial del spotlight en píxeles
RADIUS_MIN  = 20    # radio mínimo
RADIUS_MAX  = 400   # radio máximo
RADIUS_STEP = 10    # cambio de tamaño por tick del scroll
DIM_ALPHA   = 190   # oscuridad del overlay (0 = invisible, 255 = sólido)
```

## Seguridad

Spotlight fue revisado para garantizar la seguridad del usuario. Esto es exactamente lo que hace y lo que no hace:

| | Qué hace el código |
|---|---|
| Hook de teclado | Usa un listener global de teclado solo para detectar `Esc` y rastrear el estado de `Alt`. Los demás eventos de teclado se descartan de inmediato; nada se almacena ni transmite. |
| Hook de mouse | Usa un listener global de mouse solo para leer el delta del scroll mientras `Alt` está presionado y el spotlight está activo. No se almacenan posiciones del cursor. |
| `ctypes` / Win32 API | Usado exclusivamente para mantener el overlay encima de las otras ventanas y hacerlo click-through. Sin llamadas al sistema más allá de eso. |
| Red | **Cero** actividad de red. Sin conexiones, sin peticiones, nunca. |
| Escritura en disco | **Ninguna** durante el uso normal. |

> ⚠️ **Nota sobre antivirus:** Algunos antivirus pueden marcar Spotlight como sospechoso porque `pynput` usa los mismos hooks de bajo nivel de Windows (`SetWindowsHookEx`) que usan los keyloggers. Esto es un falso positivo. Al ser completamente open source, puedes verificar cada línea de código antes de ejecutarlo.

## Privacidad

Spotlight corre **100% localmente**.

- No requiere conexión a internet
- No recolecta ni transmite ningún dato
- Sin analytics, telemetría ni rastreo de ningún tipo
- No requiere cuenta de usuario

## Licencia

MIT — libre de usar, modificar y distribuir. Ver [LICENSE](LICENSE).

El ejecutable incluye dependencias de runtime con licencia LGPL, como PySide6 y pynput. Ver [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
