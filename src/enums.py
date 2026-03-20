"""
Enumeraciones para el juego de Piedra, Papel o Tijera.

Define tipos constantes para opciones de juego y resultados.
Siguiendo el principio de responsabilidad única: esta capa
solo define constantes y tipos, sin lógica.
"""
from enum import Enum


class Opcion(Enum):
    """Opciones disponibles en el juego.
    
    Representa todas las acciones que un jugador puede tomar.
    Cada opción tiene un valor numérico para validar entrada de usuario.
    
    Attributes:
        PIEDRA: Opción piedra (valor: 1)
        PAPEL: Opción papel (valor: 2)
        TIJERA: Opción tijera (valor: 3)
        SALIR: Comando para salir del juego (valor: 4)
    """
    PIEDRA = 1
    PAPEL = 2
    TIJERA = 3
    SALIR = 4


class ResultadoRonda(Enum):
    """Posibles resultados de una ronda.
    
    Define los tres posibles desenlaces de una ronda en el juego.
    
    Attributes:
        EMPATE: Los dos jugadores eligieron lo mismo
        JUGADOR: El jugador humano ganó la ronda
        COMPUTADORA: La computadora ganó la ronda
    """
    EMPATE = "Empate"
    JUGADOR = "Jugador"
    COMPUTADORA = "Computadora"