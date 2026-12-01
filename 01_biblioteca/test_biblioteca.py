"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""
from biblioteca import biblioteca
from biblioteca import libro1
from biblioteca import libro2
from biblioteca import libro3

biblioteca.agregar_libro(libro1)
biblioteca.agregar_libro(libro2)
biblioteca.agregar_libro(libro3)

encontrado = biblioteca.buscar_por_titulo("Clean Code")
if encontrado != None:
    print("Libro encontrado:", encontrado.mostrar_info())
else:
    print("Libro no encontrado")

if encontrado != None:
        encontrado.prestar()
        print("Al prestar:", encontrado.mostrar_info())

        segundo_prestamo = encontrado.prestar()
        print("Segundo préstamo:", segundo_prestamo)
        print("Estado actual:", encontrado.mostrar_info())

inexistente = biblioteca.buscar_por_titulo("Rebelión en la Granja")
print("Búsqueda inexistente:", inexistente)