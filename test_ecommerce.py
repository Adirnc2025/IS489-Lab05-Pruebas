# test_ecommerce.py

import pytest
from ecommerce import CalculadoraDescuentos

def test_debe_aplicar_descuento_correctamente():
    # 1. ARRANGE (Organizar): Se preparan los datos y objetos[cite: 130].
    calculadora = CalculadoraDescuentos()
    precio_base = 200.0
    descuento = 15.0  # 15% de descuento

    # 2. ACT (Actuar): Se ejecuta el método específico a probar[cite: 131].
    resultado = calculadora.aplicar_descuento(precio_base, descuento)

    # 3. ASSERT (Afirmar): Se verifica que el resultado sea el esperado[cite: 132].
    # El 15% de 200 es 30, por lo que el total debería ser 170.
    assert resultado == 170.0

def test_debe_rechazar_descuento_invalido():
    # Arrange
    calculadora = CalculadoraDescuentos()
    
    # Act & Assert: Comprobamos una condición límite/escenario negativo[cite: 284, 285].
    with pytest.raises(ValueError):
        calculadora.aplicar_descuento(100.0, 150.0) # Un descuento del 150% no es válido

        