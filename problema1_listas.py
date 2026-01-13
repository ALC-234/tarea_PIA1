def procesar_lista(lista):
    # 1. Eliminar números negativos
    positivos = [num for num in lista if num >= 0]

    # 2. Eliminar valores repetidos
    sin_repetidos = set(positivos)

    # 3. Ordenar de menor a mayor
    resultado = sorted(sin_repetidos)

    return resultado


# Ejemplo de prueba 
if __name__ == "__main__":
    lista_ejemplo = [4, -1, 2, 4, 3, -5, 2]
    print(procesar_lista(lista_ejemplo))
