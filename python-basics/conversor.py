"""Conversão de temperatura e comprimento."""
import math

def converter(valor, tipo):
    if not math.isfinite(valor):
        raise ValueError("Informe um valor finito.")
    if tipo == "c-f":
        if valor < -273.15:
            raise ValueError("Temperatura abaixo do zero absoluto.")
        resultado = valor * 9 / 5 + 32
    elif tipo == "f-c":
        if valor < -459.67:
            raise ValueError("Temperatura abaixo do zero absoluto.")
        resultado = (valor - 32) * 5 / 9
    elif tipo == "km-m":
        if valor < 0:
            raise ValueError("Comprimento deve ser não negativo.")
        resultado = valor * 1000
    elif tipo == "m-km":
        if valor < 0:
            raise ValueError("Comprimento deve ser não negativo.")
        resultado = valor / 1000
    else:
        raise ValueError("Conversão desconhecida.")
    if not math.isfinite(resultado):
        raise ValueError("Resultado fora do intervalo.")
    return resultado

def main():
    print("Conversões: c-f, f-c, km-m, m-km")
    try:
        tipo = input("Escolha: ").strip().lower()
        valor = float(input("Valor: "))
        print("Resultado:", round(converter(valor, tipo), 4))
    except ValueError as erro:
        print("Erro:", erro)

if __name__ == "__main__":
    main()
