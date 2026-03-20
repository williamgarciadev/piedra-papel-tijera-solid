"""
Motor del juego - Responsabilidad única: Lógica de las reglas del juego.
"""
from .enums import Opcion, ResultadoRonda


class MotorJuego:
    """Maneja la lógica central del juego Piedra, Papel o Tijera.
    
    Proporciona funciones puras (sin side effects) para determinar
    ganadores y convertir opciones a texto legible.
    
    Esta clase implementa el patrón de funciones estáticas puras,
    sin estado mutable ni dependencias de UI.
    """
    
    @staticmethod
    def determinar_ganador(eleccion_jugador: Opcion, eleccion_computadora: Opcion) -> ResultadoRonda:
        """Determina el ganador de una ronda según las reglas clásicas.
        
        Implementa la lógica pura del juego:
        - Piedra vence a Tijera
        - Papel vence a Piedra
        - Tijera vence a Papel
        
        Args:
            eleccion_jugador: Opción elegida por el jugador (PIEDRA/PAPEL/TIJERA)
            eleccion_computadora: Opción elegida por la computadora (PIEDRA/PAPEL/TIJERA)
            
        Returns:
            ResultadoRonda: El resultado (JUGADOR/COMPUTADORA/EMPATE)
            
        Raises:
            None - Esta función es pura y nunca falla
            
        Example:
            >>> resultado = MotorJuego.determinar_ganador(Opcion.PIEDRA, Opcion.TIJERA)
            >>> resultado == ResultadoRonda.JUGADOR
            True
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
        """Convierte una opción del enum a texto legible.
        
        Utilidad para la presentación de opciones en la interfaz.
        
        Args:
            opcion: Opción del juego (PIEDRA/PAPEL/TIJERA)
            
        Returns:
            str: Texto descriptivo de la opción con capitalización apropiada
            
        Example:
            >>> MotorJuego.convertir_opcion_a_texto(Opcion.PIEDRA)
            'Piedra'
        """
        textos = {
            Opcion.PIEDRA: "Piedra",
            Opcion.PAPEL: "Papel",
            Opcion.TIJERA: "Tijera"
        }
        return textos.get(opcion, "Opción desconocida")