import string

import string

def problema2_frecuencias(lista_palabras, ruta_fichero):
    """
    Recibe una lista de palabras y la ruta a un fichero de texto.
    Devuelve un diccionario con la frecuencia de cada palabra.
    """
    frecuencias = {}

    # Inicializamos el diccionario con frecuencia 0
    for palabra in lista_palabras:
        frecuencias[palabra.lower()] = 0

    # Abrimos y leemos el fichero
    with open(ruta_fichero, "r", encoding="utf-8") as fichero:
        texto = fichero.read().lower()

    # Eliminamos signos de puntuación
    texto = texto.translate(str.maketrans("", "", string.punctuation))

    # Convertimos el texto en lista de palabras
    palabras_texto = texto.split()

    # Contamos frecuencias
    for palabra in palabras_texto:
        if palabra in frecuencias:
            frecuencias[palabra] += 1

    # Devolvemos el diccionario ordenado por palabra
    return dict(sorted(frecuencias.items()))


# ---------------- PROGRAMA DE PRUEBA ----------------

if __name__ == "__main__":
    lista = ["python", "datos", "inteligencia", "aprendizaje"]

    ruta = r"C:\Users\sheli\Desktop\Alberto\Educarex\Python_Projects\texto.txt"

    resultado = problema2_frecuencias(lista, ruta)

    for palabra, frecuencia in resultado.items():
        print(f"{palabra}: {frecuencia}")
