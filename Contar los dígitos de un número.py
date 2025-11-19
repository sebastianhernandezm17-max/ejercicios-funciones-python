def contar_digitos(n):
    n = abs(n)
    contador = 0

    while n > 0:
        n //= 10
        contador += 1

    return contador
