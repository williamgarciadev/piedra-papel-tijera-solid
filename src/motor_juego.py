"""
Motor del juego - Responsabilidad única: Lógica de las reglas del juego.
"""
from .enums import Opcion, ResultadoRonda

class MotorJuego:
    """Maneja la lógica central del juego Piedra, Papel o Tijera."""
    
    @staticmethod
    def determinar_ganador(eleccion_jugador: Opcion, eleccion_computadora: Opcion) -> ResultadoRonda:
        """
        Determina el ganador de una ronda según las reglas clásicas.
        
        Args:
            eleccion_jugador: Opción elegida por el jugador
            eleccion_computadora: Opción elegida por la computadora
            
        Returns:
            ResultadoRonda: El resultado de la ronda
        """
        if eleccion_jugador == eleccion_computadora:
            return ResultadoRonda.EMPATE
        
        # Condiciones de victoria para el jugador
        condiciones_victoria = {
            (Opcion.PIEDRA, Opcion.TIJERA),
            (Opcion.PAPEL, Opcion.PIEDRA),
            (Opcion.TIJERA, Opcion.PAPEL)
        }
        
        if (eleccion_jugador, eleccion_computadora) in condiciones_victoria:
            return ResultadoRonda.JUGADOR
        else:
            return ResultadoRonda.COMPUTADORA
    
    @staticmethod
    def convertir_opcion_a_texto(opcion: Opcion) -> str:
        """
        Convierte una opción del enum a texto legible.
        
        Args:
            opcion: Opción del juego
            
        Returns:
            str: Texto descriptivo de la opción
        """
        textos = {
            Opcion.PIEDRA: "Piedra",
            Opcion.PAPEL: "Papel",
            Opcion.TIJERA: "Tijera"
        }
        return textos.get(opcion, "Opción desconocida")