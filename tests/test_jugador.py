"""Tests para src/jugador.py

Cubre:
- JugadorHumano: validación de creación, gestión de puntos
- JugadorComputadora: generación de opciones válidas
- Jugador (clase abstracta): no puede instanciarse
"""
import pytest
from src.jugador import Jugador, JugadorHumano, JugadorComputadora
from src.enums import Opcion


class TestJugadorHumano:
    """Suite de tests para JugadorHumano."""
    
    def test_crear_jugador_humano(self, jugador_humano):
        """Verifica que JugadorHumano se crea correctamente."""
        assert jugador_humano.nombre == "Tú"
        assert jugador_humano.puntos == 0
    
    def test_jugador_humano_tiene_nombre(self, jugador_humano):
        """Verifica que JugadorHumano tiene nombre defnido."""
        assert isinstance(jugador_humano.nombre, str)
        assert len(jugador_humano.nombre) > 0
    
    def test_jugador_humano_puntos_inicial_cero(self, jugador_humano):
        """Verifica que el jugador humano comienza con 0 puntos."""
        assert jugador_humano.puntos == 0
    
    def test_agregar_punto_humano(self, jugador_humano):
        """Verifica que agregar un punto incrementa correctamente."""
        jugador_humano.agregar_punto()
        assert jugador_humano.puntos == 1
    
    def test_agregar_multiples_puntos_humano(self, jugador_humano):
        """Verifica que agregar múltiples puntos funciona acumulativamente."""
        for i in range(5):
            jugador_humano.agregar_punto()
        assert jugador_humano.puntos == 5
    
    def test_reiniciar_puntos_humano(self, jugador_humano):
        """Verifica que reiniciar puntos vuelve a 0."""
        jugador_humano.agregar_punto()
        jugador_humano.agregar_punto()
        assert jugador_humano.puntos == 2
        
        jugador_humano.reiniciar_puntos()
        assert jugador_humano.puntos == 0
    
    def test_reiniciar_when_already_zero(self, jugador_humano):
        """Verifica que reiniciar cuando ya está en 0 funciona."""
        jugador_humano.reiniciar_puntos()
        assert jugador_humano.puntos == 0


class TestJugadorComputadora:
    """Suite de tests para JugadorComputadora."""
    
    def test_crear_jugador_computadora(self, jugador_computadora):
        """Verifica que JugadorComputadora se crea correctamente."""
        assert jugador_computadora.nombre == "Computadora"
        assert jugador_computadora.puntos == 0
    
    def test_computadora_tiene_nombre(self, jugador_computadora):
        """Verifica que JugadorComputadora tiene nombre definido."""
        assert isinstance(jugador_computadora.nombre, str)
        assert len(jugador_computadora.nombre) > 0
    
    def test_computadora_puntos_inicial_cero(self, jugador_computadora):
        """Verifica que la computadora comienza con 0 puntos."""
        assert jugador_computadora.puntos == 0
    
    def test_computadora_retorna_opcion_valida(self, jugador_computadora, todas_opciones):
        """Verifica que computadora siempre retorna una opción válida.
        
        Ejecuta 20 veces para asegurar que la aleatoriedad funciona.
        """
        for _ in range(20):
            opcion = jugador_computadora.obtener_eleccion()
            assert opcion in todas_opciones
    
    def test_computadora_no_retorna_salir(self, jugador_computadora):
        """Verifica que computadora NUNCA retorna la opción SALIR.
        
        La computadora solo debe retornar opciones válidas de juego.
        """
        for _ in range(20):
            opcion = jugador_computadora.obtener_eleccion()
            assert opcion != Opcion.SALIR
    
    def test_agregar_punto_computadora(self, jugador_computadora):
        """Verifica que agregar puntos funciona en computadora."""
        jugador_computadora.agregar_punto()
        assert jugador_computadora.puntos == 1
    
    def test_reiniciar_puntos_computadora(self, jugador_computadora):
        """Verifica que reiniciar puntos funciona en computadora."""
        jugador_computadora.agregar_punto()
        jugador_computadora.agregar_punto()
        jugador_computadora.reiniciar_puntos()
        assert jugador_computadora.puntos == 0


class TestJugadorAbstracta:
    """Suite de tests para la clase base Jugador (ABC)."""
    
    def test_no_se_puede_instanciar_jugador_directamente(self):
        """Verifica que Jugador no se puede instanciar directamente.
        
        Jugador es una clase abstracta, así que debe lanzar TypeError.
        """
        with pytest.raises(TypeError):
            Jugador()
    
    def test_no_se_puede_instanciar_jugador_con_nombre(self):
        """Verifica que Jugador no se puede instanciar incluso con parámetros."""
        with pytest.raises(TypeError):
            Jugador("Probando")
    
    def test_subclase_debe_implementar_obtener_eleccion(self, jugador_humano, jugador_computadora, monkeypatch):
        """Verifica que ambas subclases implementan obtener_eleccion()."""
        # No debe lanzar NotImplementedError
        # Simulamos input para JugadorHumano
        monkeypatch.setattr('builtins.input', lambda _: '1')
        assert jugador_humano.obtener_eleccion() in [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]
        
        # JugadorComputadora siempre retorna una opción válida
        assert jugador_computadora.obtener_eleccion() in [Opcion.PIEDRA, Opcion.PAPEL, Opcion.TIJERA]
    
    def test_herencia_funciona_correctamente(self, jugador_humano, jugador_computadora):
        """Verifica que ambas subclases heredan métodos de Jugador."""
        # Verificar que tienen método agregar_punto
        assert hasattr(jugador_humano, 'agregar_punto')
        assert hasattr(jugador_computadora, 'agregar_punto')
        
        # Verificar que funciona
        jugador_humano.agregar_punto()
        jugador_computadora.agregar_punto()
        assert jugador_humano.puntos == 1
        assert jugador_computadora.puntos == 1


class TestJugadorProperties:
    """Suite de tests para propiedades generales de Jugador."""
    
    def test_agregar_punto_es_positivo(self, jugador_humano):
        """Verifica que agregar puntos siempre incrementa positivamente."""
        punto_inicial = jugador_humano.puntos
        jugador_humano.agregar_punto()
        assert jugador_humano.puntos > punto_inicial
        assert jugador_humano.puntos == punto_inicial + 1
    
    def test_reiniciar_siempre_vuelve_a_cero(self, jugador_humano):
        """Verifica que reiniciar puntos siempre deja el contador en 0."""
        for _ in range(10):
            jugador_humano.agregar_punto()
        
        jugador_humano.reiniciar_puntos()
        assert jugador_humano.puntos == 0
    
    @pytest.mark.parametrize("cantidad", [1, 5, 10, 100])
    def test_agregar_n_puntos_suma_correctamente(self, jugador_humano, cantidad):
        """Verifica que agregar N puntos suma correctamente (parametrizado).
        
        Prueba con 1, 5, 10 y 100 puntos.
        """
        for _ in range(cantidad):
            jugador_humano.agregar_punto()
        assert jugador_humano.puntos == cantidad
