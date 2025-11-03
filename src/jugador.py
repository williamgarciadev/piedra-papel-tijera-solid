"""
Clase Jugador - Responsabilidad única: Representar un jugador y sus acciones.
"""
import random
from .enums import Opcion

class Jugador:
    """Clase base para representar un jugador."""
    
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.puntos = 0
    
    def obtener_eleccion(self) -> Opcion:
        """Método abstracto para obtener la elección del jugador."""
        raise NotImplementedError("Debe implementarse en la subclase")
    
    def agregar_punto(self):
        """Agrega un punto al jugador."""
        self.puntos += 1
    
    def reiniciar_puntos(self):
        """Reinicia los puntos del jugador."""
        self.puntos = 0

class JugadorHumano(Jugador):
    """Jugador humano que interactúa por consola."""
    
    def __init__(self):
        super().__init__("Tú")
    
    def obtener_eleccion(self) -> Opcion:
        """Obtiene la elección del jugador humano mediante input."""
        while True:
            try:
                eleccion = int(input("\nElige tu opción (1-4): "))
                if eleccion in [op.value for op in Opcion]:
                    return Opcion(eleccion)
                else:
                    print("Por favor, elige una opción válida (1-4)")
            except ValueError:
                print("Por favor, ingresa un número válido")

class JugadorComputadora(Jugador):
    """Jugador controlado por la computadora."""
    
    def __init__(self):
        super().__init__("Computadora")
    
    def obtener_eleccion(self) -> Opcion:
        """Obtiene una elección aleatoria para la computadora."""
        # Solo opciones de juego, sin SALIR
        opciones_juego = [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]
        return random.choice(opciones_juego)