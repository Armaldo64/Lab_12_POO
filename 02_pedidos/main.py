"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""

from pedido import Pedido
from producto import Producto

def main():
    producto1 = Producto("Teclado mecánico", 45.0)
    producto2 = Producto("Mouse inalámbrico", 25.5)

    pedido = Pedido("Armando")
    pedido.agregar_producto(producto1)
    pedido.agregar_producto(producto2)

    print("Total:", pedido.calcular_total())
    print(pedido.mostrar_resumen())


if __name__ == "__main__":
    main()