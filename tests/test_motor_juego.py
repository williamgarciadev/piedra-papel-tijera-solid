"""Tests para src/motor_juego.py

Cubre:
- Casos de éxito (victoria en todas las direcciones)
- Casos de empate
- Conversión de opciones a texto
"""
import pytest
from src.motor_juego import MotorJuego
from src.enums import Opcion, ResultadoRonda


class TestMotorJuego:
    """Suite de tests para MotorJuego."""
    
    # ========== TESTS DE CASO DE ÉXITO ==========
    
    def test_piedra_gana_a_tijera(self, motor):
        """Verifica que piedra vence a tijera."""
        resultado = motor.determinar_ganador(Opcion.PIEDRA, Opcion.TIJERA)
        assert resultado == ResultadoRonda.JUGADOR
    
    def test_papel_gana_a_piedra(self, motor):
        """Verifica que papel vence a piedra."""
        resultado = motor.determinar_ganador(Opcion.PAPEL, Opcion.PIEDRA)
        assert resultado == ResultadoRonda.JUGADOR
    
    def test_tijera_gana_a_papel(self, motor):
        """Verifica que tijera vence a papel."""
        resultado = motor.determinar_ganador(Opcion.TIJERA, Opcion.PAPEL)
        assert resultado == ResultadoRonda.JUGADOR
    
    # ========== TESTS DE CASO LÍMITE - EMPATE ==========
    
    def test_empate_piedra_con_piedra(self, motor):
        """Verifica empate cuando ambos eligen piedra."""
        resultado = motor.determinar_ganador(Opcion.PIEDRA, Opcion.PIEDRA)
        assert resultado == ResultadoRonda.EMPATE
    
    def test_empate_papel_con_papel(self, motor):
        """Verifica empate cuando ambos eligen papel."""
        resultado = motor.determinar_ganador(Opcion.PAPEL, Opcion.PAPEL)
        assert resultado == ResultadoRonda.EMPATE
    
    def test_empate_tijera_con_tijera(self, motor):
        """Verifica empate cuando ambos eligen tijera."""
        resultado = motor.determinar_ganador(Opcion.TIJERA, Opcion.TIJERA)
        assert resultado == ResultadoRonda.EMPATE
    
    @pytest.mark.parametrize("opcion", [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA])
    def test_empate_parametrizado(self, motor, opcion):
        """Verifica empate para cualquier opción idéntica (test parametrizado).
        
        Este test se ejecuta 3 veces, una para cada opción válida.
        """
        resultado = motor.determinar_ganador(opcion, opcion)
        assert resultado == ResultadoRonda.EMPATE
    
    # ========== TESTS DE PÉRDIDA (COMPUTADORA GANA) ==========
    
    def test_computadora_gana_piedra_vs_papel(self, motor):
        """Verifica que computadora gana cuando elige papel vs piedra."""
        resultado = motor.determinar_ganador(Opcion.PIEDRA, Opcion.PAPEL)
        assert resultado == ResultadoRonda.COMPUTADORA
    
    def test_computadora_gana_papel_vs_tijera(self, motor):
        """Verifica que computadora gana cuando elige tijera vs papel."""
        resultado = motor.determinar_ganador(Opcion.PAPEL, Opcion.TIJERA)
        assert resultado == ResultadoRonda.COMPUTADORA
    
    def test_computadora_gana_tijera_vs_piedra(self, motor):
        """Verifica que computadora gana cuando elige piedra vs tijera."""
        resultado = motor.determinar_ganador(Opcion.TIJERA, Opcion.PIEDRA)
        assert resultado == ResultadoRonda.COMPUTADORA
    
    # ========== TESTS DE CONVERSIÓN DE OPCIONES ==========
    
    def test_convertir_piedra_a_texto(self, motor):
        """Verifica conversión de PIEDRA a 'Piedra'."""
        texto = motor.convertir_opcion_a_texto(Opcion.PIEDRA)
        assert texto == "Piedra"
    
    def test_convertir_papel_a_texto(self, motor):
        """Verifica conversión de PAPEL a 'Papel'."""
        texto = motor.convertir_opcion_a_texto(Opcion.PAPEL)
        assert texto == "Papel"
    
    def test_convertir_tijera_a_texto(self, motor):
        """Verifica conversión de TIJERA a 'Tijera'."""
        texto = motor.convertir_opcion_a_texto(Opcion.TIJERA)
        assert texto == "Tijera"
    
    @pytest.mark.parametrize("opcion,esperado", [
        (Opcion.PIEDRA, "Piedra"),
        (Opcion.PAPEL, "Papel"),
        (Opcion.TIJERA, "Tijera"),
    ])
    def test_convertir_opciones_parametrizado(self, motor, opcion, esperado):
        """Verifica conversión para todas las opciones (test parametrizado)."""
        texto = motor.convertir_opcion_a_texto(opcion)
        assert texto == esperado
    
    # ========== TESTS DE PROPIEDADES (REGLAS DEL JUEGO) ==========
    
    def test_resultado_siempre_es_valido(self, motor, todas_opciones):
        """Verifica que el resultado siempre es uno de los válidos.
        
        Pour cualquier combinación de opciones válidas, el resultado
        debe ser JUGADOR, COMPUTADORA o EMPATE.
        """
        for op1 in todas_opciones:
            for op2 in todas_opciones:
                resultado = motor.determinar_ganador(op1, op2)
                assert resultado in [ResultadoRonda.JUGADOR, ResultadoRonda.COMPUTADORA, ResultadoRonda.EMPATE]
    
    def test_inversibilidad_ganador_perdedor(self, motor):
        """Verifica que si A gana a B, entonces B pierde a A.
        
        Propiedad de simetría inversa del juego.
        """
        resultado_normal = motor.determinar_ganador(Opcion.PIEDRA, Opcion.TIJERA)
        resultado_inverso = motor.determinar_ganador(Opcion.TIJERA, Opcion.PIEDRA)
        
        # Si jugador gana, computadora debe perder
        assert resultado_normal == ResultadoRonda.JUGADOR
        assert resultado_inverso == ResultadoRonda.COMPUTADORA
