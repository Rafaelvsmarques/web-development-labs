"""Média e situação didática; não representa regra de uma faculdade."""
import math

def avaliar(notas):
    if not notas:
        raise ValueError("Informe pelo menos uma nota.")
    for nota in notas:
        if not math.isfinite(nota) or not 0 <= nota <= 10:
            raise ValueError("As notas devem estar entre 0 e 10.")
    media = sum(notas) / len(notas)
    if media >= 7:
        situacao = "Aprovado"
    elif media >= 5:
        situacao = "Recuperação"
    else:
        situacao = "Reforço"
    return media, situacao

def main():
    try:
        notas = [float(n.strip()) for n in input("Notas separadas por vírgula: ").split(",")]
        media, situacao = avaliar(notas)
        print(f"Média: {media:.2f} | {situacao}")
    except ValueError as erro:
        print("Erro:", erro)

if __name__ == "__main__":
    main()
