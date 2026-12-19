def sin_duplicados(lista):
    if not isinstance(lista, list):
        raise TypeError("El argumento debe ser una lista")
    lista_sin_duplicados = []
    for elemento in lista:
        if elemento not in lista_sin_duplicados:
            lista_sin_duplicados.append(elemento)
    return lista_sin_duplicados


print(sin_duplicados([1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 2, 2, 2, 2, 2, 2, 2, 2, 2]))
