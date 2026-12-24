"""Prática de funções e entrada de dados."""
import math

def calcular(a, operador, b):
    if not math.isfinite(a) or not math.isfinite(b):
        raise ValueError("Informe números finitos.")
    if operador == "+":
        resultado = a + b
    elif operador == "-":
        resultado = a - b
    elif operador == "*":
        resultado = a * b
    elif operador == "/":
        if b == 0:
            raise ValueError("Não é possível dividir por zero.")
        resultado = a / b
    else:
        raise ValueError("Operação inválida.")
    if not math.isfinite(resultado):
        raise ValueError("Resultado fora do intervalo.")
    return resultado

def main():
    try:
        a = float(input("Primeiro número: "))
        op = input("Operação (+, -, *, /): ").strip()
        b = float(input("Segundo número: "))
        print("Resultado:", calcular(a, op, b))
    except ValueError as erro:
        print("Erro:", erro)

if __name__ == "__main__":
    main()
