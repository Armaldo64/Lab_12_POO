"""Pega aquí TU implementación del prelaboratorio y amplíala durante el laboratorio.

No hay solución base ni métodos por completar: recupera tu archivo propio.
"""
class Libro:
    def __init__(self, titulo, autor, anio):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self):
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self):
        self._disponible = True

    def mostrar_info(self):
        if self._disponible:
            estado = "Disponible"
        else:
            estado = "Prestado"
        return f"Título: {self.titulo}, Autor: {self.autor}, Año: {self.anio}, Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def listar_disponibles(self):
        disponibles = []
        for libro in self.libro:
            if libro.disponible == True:
                disponibles.append(libro)
        return disponibles

    def prestar_por_titulo(self, titulo):
        libro = self.buscar_por_titulo(titulo)
        if libro is None:
            return False
        if libro.prestar() == True:
            return True
        return False



if __name__ == "__main__":
    biblioteca = Biblioteca()
    libro1 = Libro("Fausto", "Johann Wolfgang von Goethe", 1808)
    libro2 = Libro("La Odisea", "Homero", -800)
    libro3 = Libro("1984", "George Orwell", 1949)

    biblioteca.agregar_libro(libro1)
    biblioteca.agregar_libro(libro2)
    biblioteca.agregar_libro(libro3)

    encontrado = biblioteca.buscar_por_titulo("Fausto")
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

        encontrado.devolver()
        print("Al devolver:", encontrado.mostrar_info())

    inexistente = biblioteca.buscar_por_titulo("Rebelión en la Granja")
    print("Búsqueda inexistente:", inexistente)