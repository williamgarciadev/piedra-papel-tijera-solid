"""
Data Transfer Objects (DTOs) para el juego.

Los DTOs facilitan la transferencia de datos entre capas del sistema,
reduciendo acoplamiento y mejorando la testabilidad.
"""
from dataclasses import dataclass
from .enums import Opcion, ResultadoRonda


@dataclass
class RondaInfo:
    """Información completa de una ronda del juego.
    
    Encapsula todos los datos necesarios para registrar y comunicar
    el resultado de una ronda entre las diferentes capas de la aplicación.
    
    Attributes:
        eleccion_jugador (Opcion): Opción elegida por el jugador (PIEDRA/PAPEL/TIJERA)
        eleccion_computadora (Opcion): Opción elegida por la computadora (PIEDRA/PAPEL/TIJERA)
        resultado (ResultadoRonda): Resultado general (JUGADOR/COMPUTADORA/EMPATE)
        ganador_nombre (str): Nombre legible del ganador ("Tú", "Computadora", "Empate")
        
    Example:
        >>> ronda = RondaInfo(
        ...     eleccion_jugador=Opcion.PIEDRA,
        ...     eleccion_computadora=Opcion.TIJERA,
        ...     resultado=ResultadoRonda.JUGADOR,
        ...     ganador_nombre="Tú"
        ... )
        >>> ronda.ganador_nombre
        'Tú'
    """
    eleccion_jugador: Opcion
    eleccion_computadora: Opcion
    resultado: ResultadoRonda
    ganador_nombre: str
