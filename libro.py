"""
Taller Práctico - Semana 2: Mi primer modelo orientado a objetos en Python
Asignatura: Programación Orientada a Objetos
Universidad Estatal Amazónica

Objeto del mundo real: un LIBRO de una biblioteca.
El programa define la clase Libro con sus atributos y métodos,
crea dos objetos diferentes y los utiliza.
"""


class Libro:
    """Representa un libro que se puede prestar y devolver en una biblioteca."""

    def __init__(self, titulo, autor, anio_publicacion, paginas):
        # Atributos del objeto
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion
        self.paginas = paginas
        self.disponible = True  # todo libro nuevo empieza disponible

    def mostrar_informacion(self):
        """Muestra en pantalla los datos del libro."""
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Título:      {self.titulo}")
        print(f"Autor:       {self.autor}")
        print(f"Año:         {self.anio_publicacion}")
        print(f"Páginas:     {self.paginas}")
        print(f"Estado:      {estado}")

    def prestar(self):
        """Presta el libro solo si está disponible."""
        if self.disponible:
            self.disponible = False
            print(f"Se prestó el libro '{self.titulo}'.")
        else:
            print(f"El libro '{self.titulo}' ya está prestado.")

    def devolver(self):
        """Devuelve el libro a la biblioteca."""
        if not self.disponible:
            self.disponible = True
            print(f"Se devolvió el libro '{self.titulo}'.")
        else:
            print(f"El libro '{self.titulo}' no estaba prestado.")

    def calcular_antiguedad(self, anio_actual):
        """Devuelve cuántos años tiene el libro desde su publicación."""
        return anio_actual - self.anio_publicacion


def separador(texto):
    print("\n" + "=" * 45)
    print(texto)
    print("=" * 45)


# ---------------- Programa principal ----------------
if __name__ == "__main__":
    # Creación de dos objetos diferentes a partir de la clase Libro
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967, 471)
    libro2 = Libro("Huasipungo", "Jorge Icaza", 1934, 224)

    separador("Información inicial de los libros")
    libro1.mostrar_informacion()
    print("-" * 45)
    libro2.mostrar_informacion()

    separador("Préstamos y devoluciones")
    libro1.prestar()
    libro1.prestar()      # intento de prestar un libro ya prestado
    libro2.devolver()     # intento de devolver un libro que no estaba prestado
    libro1.devolver()

    separador("Antigüedad de los libros (año 2026)")
    for libro in (libro1, libro2):
        print(f"'{libro.titulo}' tiene {libro.calcular_antiguedad(2026)} años.")

    separador("Estado final")
    libro1.prestar()
    libro1.mostrar_informacion()
    print("-" * 45)
    libro2.mostrar_informacion()
