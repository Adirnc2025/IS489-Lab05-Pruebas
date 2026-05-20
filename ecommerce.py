# ecommerce.py

class CalculadoraDescuentos:
    def aplicar_descuento(self, precio_base, porcentaje_descuento):
        """
        Aplica un descuento a un precio base.
        """
        if porcentaje_descuento < 0 or porcentaje_descuento > 100:
            raise ValueError("El porcentaje de descuento debe estar entre 0 y 100")
        
        monto_descuento = precio_base * (porcentaje_descuento / 100)
        return precio_base - monto_descuento
    