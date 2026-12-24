class Libro:
    def __init__(self, titulo, autor, categoria, copias):
        self.titulo = titulo
        self.autor = autor
        self.categoria = categoria
        self.copias = copias
        self.cantidad_prestamos = 0

    @property
    def copias(self):
        return self._copias

    @copias.setter
    def copias(self, valor) -> None:
        if not isinstance(valor, int):
            raise ValueError("El numero de copias debe ser un entero")
        if valor < 0:
            raise ValueError("El numero de copias no puede ser negativo")
        self._copias = valor

    @staticmethod
    def es_titulo_valido(titulo) -> bool:
        if not isinstance(titulo, str):
            raise ValueError("El titulo debe ser una cadena de caracteres")
        if len(titulo) == 0:
            raise ValueError("El titulo no puede estart vacio")
        return True
