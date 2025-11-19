def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

def calculadora():
    a = float(input("Primer número: "))
    b = float(input("Segundo número: "))

    operacion = input("Escribe +, -, *, / : ")

    if operacion == "+":
        print(sumar(a, b))
    elif operacion == "-":
        print(restar(a, b))
    elif operacion == "*":
        print(multiplicar(a, b))
    elif operacion == "/":
        print(dividir(a, b))
    else:
        print("Operación inválida")
