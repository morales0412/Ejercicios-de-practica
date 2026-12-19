class ExceptionBiblioteca(Exception):
    def __init__(self, mensaje):
        self.mensaje = mensaje


class LibroNodisponibleError(ExceptionBiblioteca):
    def __init__(self, libro):
        self.libro = libro
        self.titulo = libro.titulo
        mensaje = f"El libro '{self.titulo}' no esta disponible para préstamo."
        super().__init__(mensaje)


class LimitePrestamosError(ExceptionBiblioteca):
    def __init__(self, usuario):
        self.usuario = usuario
        self.nombre = usuario.nombre
        self.limite = usuario.limite_prestamnos()
        mensaje = f"El usuario '{self.nombre}' ha alcanzado el limite de prestamos permitidos ({self.limite}). "
        super().__init__(mensaje)
