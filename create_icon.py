"""
Convierte icon/icon.png a spotlight.ico con múltiples tamaños.
Ejecutar una sola vez: python create_icon.py
"""
from PIL import Image
import os

SIZES   = [16, 32, 48, 64, 128, 256]
SRC     = os.path.join('icon', 'icon.png')
OUTPUT  = 'spotlight.ico'

src = Image.open(SRC).convert('RGBA')

src.save(
    OUTPUT,
    format='ICO',
    sizes=[(s, s) for s in SIZES],
)
print(f'{OUTPUT} creado con tamaños: {SIZES}')
