from excepciones import LibroNodisponibleError, LimitePrestamosError
from usuario import Usuario
from libro import Libro
from functools import reduce


class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.usuario = []
        self.libros = []

    def agregar_usuario(self, usuario):
        if not isinstance(usuario, Usuario):
            raise ValueError("El usuario debe ser una instancia de la clase Usuario")
        self.usuario.append(usuario)

    def agregar_libro(self, libro):
        if not isinstance(libro, Libro):
            raise ValueError("El libro debe ser una instancia de la clase Libro")
        self.libros.append(libro)

    def prestar_libro(self, usuario, libro):
        if libro not in self.libros:
            raise ValueError("El libro no pertenece a la biblioteca")
        if usuario not in self.usuario:
            raise ValueError("El usuario no pertenece a la biblioteca")
        if libro.copias <= 0:
            raise LibroNodisponibleError(libro)
        if len(usuario.prestamos) >= usuario.limite_prestamos():
            raise LimitePrestamosError(usuario)
        libro.copias -= 1
        usuario.prestamos.append(libro)
        libro.cantidad_prestamos += 1

    def devolver_libro(self, usuario, libro):
        if libro not in usuario.prestamos:
            raise ValueError(f"El usuario no tiene prestado este libro {libro.titulo}")
        libro.copias += 1
        usuario.prestamos.remove(libro)

    def libros_por_categoria(self):
        libros_categoria = {}
        for libro in self.libros:
            libros_categoria[libro.categoria] = (
                libros_categoria.get(libro.categoria, 0) + 1
            )
        return libros_categoria

    def libro_mas_prestado(self):
        if not self.libros:
            return None
        return reduce(
            lambda libro1, libro2: (
                libro1
                if libro1.cantidad_prestamos > libro2.cantidad_prestamos
                else libro2
            ),
            self.libros,
        )
