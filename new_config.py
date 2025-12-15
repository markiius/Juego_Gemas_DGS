import pygame

# Dimensiones
ANCHO_VENTANA = 800
ALTO_VENTANA = 600
TILE_SIZE = 40
FPS = 60

# Colores
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
AZUL = (0, 0, 255)
ROJO = (255, 0, 0)
VERDE = (0, 255, 0)
GRIS = (128, 128, 128)

# Mapa: 
# M = Muro
# . = Suelo 
# P = Jugador (Inicio)
# G = Gema
# E = Enemigo (Fantasma)
MAPA_NIVEL_1 = [
    "MMMMMMMMMMMMMMMMMMMM",
    "M..................M",
    "M.P................M",
    "M...MMMM....MMMM...M",
    "M...M..M....M..G...M",
    "M...M..M....M..M...M",
    "M...G..M....M..M...M",
    "M......M....M......M",
    "M.E..............E.M",
    "M......MMMMMM......M",
    "M..G...M....M...G..M",
    "M..M...M....M...M..M",
    "M..M...G....M...M..M",
    "M..................M",
    "MMMMMMMMMMMMMMMMMMMM",
]
