"""Configuración y fixtures compartidas para tests.

Las fixtures aquí definidas están disponibles para todos los tests
en la carpeta tests/ y sus subdirectorios.
"""
import pytest
from src.motor_juego import MotorJuego
from src.jugador import JugadorHumano, JugadorComputadora
from src.enums import Opcion, ResultadoRonda


@pytest.fixture
def motor():
    """Fixture: Motor de juego limpio para cada test.
    
    Returns:
        MotorJuego: Instancia fresca del motor sin estado previo
    """
    return MotorJuego()


@pytest.fixture
def jugador_humano():
    """Fixture: Jugador humano limpio para cada test.
    
    Returns:
        JugadorHumano: Instancia fresca del jugador humano
    """
    return JugadorHumano()


@pytest.fixture
def jugador_computadora():
    """Fixture: Jugador computadora limpio para cada test.
    
    Returns:
        JugadorComputadora: Instancia fresca del jugador computadora
    """
    return JugadorComputadora()


@pytest.fixture
def todas_opciones():
    """Fixture: Lista de todas las opciones de juego válidas.
    
    Returns:
        list: [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]
    """
    return [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]


@pytest.fixture
def opcion_salir():
    """Fixture: Opción de salir del juego.
    
    Returns:
        Opcion: Opcion.SALIR
    """
    return Opcion.SALIR
