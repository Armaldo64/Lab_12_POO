"""Escribe aquí al menos 3 pruebas pytest de tu propia biblioteca.

Sugerencias: buscar título existente, rechazo de segundo préstamo,
lista de libros disponibles tras prestar uno.
"""
from biblioteca import Libro, Biblioteca

def _crear_biblioteca():
    b = Biblioteca()
    b.agregar_libro(Libro("Fausto", "Johann Wolfgang von Goethe", 1808))
    b.agregar_libro(Libro("1984", "George Orwell", 1949))
    return b


def test_libro_encontrado():
    b = _crear_biblioteca()
    encontrado = b.buscar_por_titulo("fausto")
    assert encontrado is not None
    assert encontrado.titulo == "Fausto"


def test_prestamo_valido():
    b = _crear_biblioteca()
    resultado = b.prestar_por_titulo("1984")
    assert resultado is True
    assert len(b.listar_disponibles()) == 1


def test_prestamo_repetido_o_inexistente():
    b = _crear_biblioteca()
    assert b.prestar_por_titulo("1984") is True
    assert b.prestar_por_titulo("1984") is False
    assert b.prestar_por_titulo("Título Inexistente") is False
