
def media(notas):
    return sum(notas) / len(notas)

def maior_nota(notas):
    return max(notas)

def menor_nota(notas):
    return min(notas)

def conceito(media):
    if media >= 9:
        return "A"
    elif media >= 7:
        return "B"
    elif media >= 5:
        return "C"
    else:
        return "D"

def relatorio(nome, notas):
    m = media(notas)
    maior = maior_nota(notas)
    menor = menor_nota(notas)
    c = conceito(m)

    print(f"Aluno: {nome}")
    print(f"Média: {m:.1f}")
    print(f"Maior nota: {maior}")
    print(f"Menor nota: {menor}")
    print(f"Conceito: {c}")

# Programa Principal
nome = input("Digite o nome do aluno: ")
notas = list(map(float, input("Digite as notas separadas por espaço: ").split()))

relatorio(nome, notas)
