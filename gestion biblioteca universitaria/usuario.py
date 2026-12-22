from abc import ABC, abstractmethod


class Usuario(ABC):
    contador = 0

    def __init__(self, nombre, codigo):
        self.nombre = nombre
        self.codigo = codigo
        self.prestamos = []
        Usuario.contador += 1

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor) -> None:
        if not isinstance(valor, str):
            raise ValueError("El nombre debe ser caracteres")
        if len(valor) == 0:
            raise ValueError("El nombre no puede estar vacio")
        self._nombre = valor

    @property
    def codigo(self):
        return self._codigo

    @codigo.setter
    def codigo(self, valor) -> None:
        if not isinstance(valor, str):
            raise ValueError("El codigo debe ser caracteres")
        if len(valor) != 8:
            raise ValueError("El codigo debe tener 8 caracteres")
        self._codigo = valor

    @classmethod
    def obtener_total_usuarios(cls) -> int:
        return cls.contador

    @abstractmethod
    def limite_prestamos(self):
        pass

    def __str__(self):
        return f"Usuario: {self.nombre}, Codigo: {self.codigo}, Prestamos: {len(self.prestamos)}"


class Estudiante(Usuario):
    def limite_prestamos(self):
        return 3


class Profesor(Usuario):
    def limite_prestamos(self):
        return 5
