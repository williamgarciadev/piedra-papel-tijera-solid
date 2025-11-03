"""
Enumeraciones para el juego de Piedra, Papel o Tijera.
Siguiendo el principio de responsabilidad única.
"""
from enum import Enum

class Opcion(Enum):
    """Opciones disponibles en el juego."""
    PIEDRA = 1
    PAPEL = 2
    TIJERA = 3
    SALIR = 4

class ResultadoRonda(Enum):
    """Posibles resultados de una ronda."""
    EMPATE = "Empate"
    JUGADOR = "Jugador"
    COMPUTADORA = "Computadora"