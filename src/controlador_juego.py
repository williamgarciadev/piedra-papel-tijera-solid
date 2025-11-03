"""
Controlador principal del juego - Responsabilidad única: Orquestar el flujo del juego.
"""
from .enums import Opcion, ResultadoRonda
from .jugador import JugadorHumano, JugadorComputadora
from .motor_juego import MotorJuego
from .interfaz_usuario import InterfazUsuario

class ControladorJuego:
    """Controla el flujo principal del juego."""
    
    def __init__(self):
        """Inicializa el controlador con los jugadores."""
        self.jugador_humano = JugadorHumano()
        self.jugador_computadora = JugadorComputadora()
        self.motor = MotorJuego()
        self.interfaz = InterfazUsuario()
    
    def iniciar_juego(self):
        """Inicia y controla el bucle principal del juego."""
        self.interfaz.mostrar_bienvenida()
        
        while True:
            self.interfaz.mostrar_menu()
            eleccion_jugador = self.jugador_humano.obtener_eleccion()
            
            # Si el jugador elige salir, terminar el juego
            if eleccion_jugador == Opcion.SALIR:
                break
            
            # Obtener elección de la computadora y jugar la ronda
            eleccion_computadora = self.jugador_computadora.obtener_eleccion()
            self._jugar_ronda(eleccion_jugador, eleccion_computadora)
        
        # Mostrar resultado final
        self.interfaz.mostrar_resultado_final(self.jugador_humano, self.jugador_computadora)
    
    def _jugar_ronda(self, eleccion_jugador: Opcion, eleccion_computadora: Opcion):
        """
        Juega una ronda completa.
        
        Args:
            eleccion_jugador: Opción elegida por el jugador
            eleccion_computadora: Opción elegida por la computadora
        """
        # Determinar ganador
        resultado = self.motor.determinar_ganador(eleccion_jugador, eleccion_computadora)
        
        # Mostrar resultado
        self.interfaz.mostrar_resultado_ronda(
            self.jugador_humano, 
            self.jugador_computadora,
            eleccion_jugador, 
            eleccion_computadora, 
            resultado
        )
        
        # Actualizar puntuación
        self._actualizar_puntuacion(resultado)
        
        # Mostrar puntuación actual
        self.interfaz.mostrar_puntuacion_actual(self.jugador_humano, self.jugador_computadora)
    
    def _actualizar_puntuacion(self, resultado: ResultadoRonda):
        """
        Actualiza la puntuación según el resultado.
        
        Args:
            resultado: Resultado de la ronda
        """
        if resultado == ResultadoRonda.JUGADOR:
            self.jugador_humano.agregar_punto()
        elif resultado == ResultadoRonda.COMPUTADORA:
            self.jugador_computadora.agregar_punto()
        # Los empates no suman puntos