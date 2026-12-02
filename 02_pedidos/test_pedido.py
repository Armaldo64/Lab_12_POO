"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from pedido import Pedido
from producto import Producto

def test_total_dos_productos():
    pedido = Pedido("Cliente prueba")
    pedido.agregar_producto(Producto("Libro", 15.0))
    pedido.agregar_producto(Producto("Cuaderno", 5.0))
    assert pedido.calcular_total() == 20.0


def test_pedido_vacio():
    pedido = Pedido("Cliente vacío")
    assert pedido.calcular_total() == 0
    assert "sin productos" in pedido.mostrar_resumen().lower()


def test_rechazo_tipo_incorrecto():
    pedido = Pedido("Cliente inválido")
    lanzo_type_error = False
    try:
        pedido.agregar_producto("no es un producto")
    except TypeError:
        lanzo_type_error = True
    assert lanzo_type_error


def test_precio_no_valido():
    lanzo_value_error = False
    try:
        Producto("Artículo gratis", 0)
    except ValueError:
        lanzo_value_error = True
    assert lanzo_value_error

if __name__ == "__main__":
    test_total_dos_productos()
    test_pedido_vacio()
    test_rechazo_tipo_incorrecto()
    test_precio_no_valido()
    print("Todos los test fueron válidos")