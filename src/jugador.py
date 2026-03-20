"""
Clase Jugador - Responsabilidad única: Representar un jugador y sus acciones.
"""
import random
from abc import ABC, abstractmethod
from .enums import Opcion

class Jugador(ABC):
    """Interfaz abstracta para jugadores del juego.
    
    Define el contrato que deben cumplir todos los tipos de jugadores
    (humano, computadora, IA, etc.).
    
    Attributes:
        nombre (str): Nombre del jugador
        puntos (int): Puntos acumulados en el juego
    """
    
    def __init__(self, nombre: str):
        """Inicializa un jugador con nombre y puntuación inicial.
        
        Args:
            nombre: Nombre del jugador
        """
        self.nombre = nombre
        self.puntos = 0
    
    @abstractmethod
    def obtener_eleccion(self) -> Opcion:
        """Obtiene la elección del jugador para esta ronda.
        
        Must be implemented by subclasses with specific behavior
        (e.g., user input for humans, random for AI).
        
        Returns:
            Opcion: La opción elegida (PIEDRA, PAPEL, TIJERA)
        """
        pass
    
    def agregar_punto(self) -> None:
        """Agrega un punto al jugador.
        
        Increments the player's score by one. Typically called after
        winning a round.
        """
        self.puntos += 1
    
    def reiniciar_puntos(self) -> None:
        """Reinicia los puntos del jugador a cero.
        
        Resets the player's score. Useful for starting a new game.
        """
        self.puntos = 0

class JugadorHumano(Jugador):
    """Implementación de jugador humano interactivo.
    
    Permite que un usuario ingrese su elección a través de la consola.
    Valida la entrada y reintenta si es inválida.
    """
    
    def __init__(self):
        """Inicializa jugador humano con nombre predefinido."""
        super().__init__("Tú")
    
    def obtener_eleccion(self) -> Opcion:
        """Obtiene la elección del jugador humano mediante input.
        
        Prompts the user to enter a valid option (1-3) and keeps asking
        until a valid choice is made.
        
        Returns:
            Opcion: La opción elegida por el usuario
            
        Raises:
            ValueError: Internally caught and retried if invalid input
        """
        while True:
            try:
                eleccion = int(input("\nElige tu opción (1-3): "))
                if eleccion in [op.value for op in [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]]:
                    return Opcion(eleccion)
                else:
                    print("Por favor, elige una opción válida (1-3)")
            except ValueError:
                print("Por favor, ingresa un número válido")

class JugadorComputadora(Jugador):
    """Implementación de jugador controlado por la computadora.
    
    Proporciona una elección aleatoria válida para jugar contra el usuario.
    """
    
    def __init__(self):
        """Inicializa jugador computadora con nombre predefinido."""
        super().__init__("Computadora")
    
    def obtener_eleccion(self) -> Opcion:
        """Obtiene una elección aleatoria para la computadora.
        
        Randomly selects from valid game options (no SALIR option).
        
        Returns:
            Opcion: Opción aleatoria (PIEDRA, PAPEL, o TIJERA)
        """
        # Solo opciones de juego, sin SALIR
        opciones_juego = [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]
        return random.choice(opciones_juego)