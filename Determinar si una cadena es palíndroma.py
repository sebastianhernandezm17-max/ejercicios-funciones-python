def es_palindromo(cadena):
    cadena = cadena.replace(" ", "").lower()
    al_reves = ""

    for letra in cadena:
        al_reves = letra + al_reves

    return cadena == al_reves
