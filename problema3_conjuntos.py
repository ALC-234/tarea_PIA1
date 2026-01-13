def problema3_conjuntos(lista1, lista2):
    """
    Recibe dos listas de enteros y devuelve un diccionario con:
    - intersección
    - unión
    - diferencia simétrica
    """
    conjunto1 = set(lista1)
    conjunto2 = set(lista2)

    resultado = {
        "interseccion": conjunto1 & conjunto2,
        "union": conjunto1 | conjunto2,
        "diferencia_simetrica": conjunto1 ^ conjunto2
    }

    return resultado


# ---------------- PROGRAMA DE PRUEBA ----------------

if __name__ == "__main__":
    lista_a = [1, 2, 3, 4, 5]
    lista_b = [4, 5, 6, 7]

    resultado = problema3_conjuntos(lista_a, lista_b)

    print("Intersección:", resultado["interseccion"])
    print("Unión:", resultado["union"])
    print("Diferencia simétrica:", resultado["diferencia_simetrica"])
