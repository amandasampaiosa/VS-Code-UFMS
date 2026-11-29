# MODULO 5 - DEPURACAO E DOCUMENTACAO
# ALGORITMOS E PROGRAMACAO I

# PROBLEMA 1 - CONSUMO DE AGUA

def p01():
    """Calcula o consumo de agua entre duas leituras."""

    # Erro corrigido: faltava fechar o parenteses.
    anterior = int(input())

    # Erro corrigido: a leitura deve ser inteira.
    atual = int(input())

    # Erro corrigido: a subtracao estava invertida.
    consumo = atual - anterior

    # Erro corrigido: nome da variavel incorreto.
    print(consumo)


# PROBLEMA 2 - FRETE DE ENTREGAS

def p02():
    """Calcula o valor total do frete."""

    tarifa = float(input())
    peso = float(input())

    # Erro corrigido: faltava fechar o parenteses.
    valor = float(input())

    # Erro corrigido: multiplicar peso pelo valor por kg.
    frete = tarifa + peso * valor

    # Erro corrigido: variavel total nao existia.
    print(f"{frete:.2f}")


# PROBLEMA 3 - QUALIDADE DO AR

def p03():
    """Classifica o indice de qualidade do ar."""

    iqa = int(input())

    # Erros corrigidos: dois pontos, limites e elif.
    if iqa <= 50:
        print("Boa")
    elif iqa <= 100:
        print("Moderada")
    elif iqa <= 150:
        print("Ruim")
    else:
        print("Muito ruim")


# PROBLEMA 4 - CONTROLE DE ESTACIONAMENTO

def p04():
    """Conta motocicletas e automoveis."""

    n = int(input())

    moto = 0
    auto = 0

    # Erro corrigido: faltavam dois pontos no for.
    for i in range(n):
        t = input().strip().upper()

        # Erro corrigido: usar == em vez de =.
        if t == "M":
            moto += 1
        elif t == "A":
            # Erro corrigido: usar += para acumular.
            auto += 1

    # Erro corrigido: total nao estava definido.
    print(n)
    print(moto)
    print(auto)


# PROBLEMA 5 - MONITORAMENTO CLIMATICO

def p05():
    """Calcula maior, menor e media das temperaturas."""

    n = int(input())

    # Erro corrigido: faltava fechar o parenteses.
    temps = list(map(float, input().split()))

    # Erro corrigido: iniciar no indice zero.
    maior = temps[0]
    menor = temps[0]
    soma = 0

    for t in temps:

        # Erro corrigido: comparacao invertida.
        if t > maior:
            maior = t

        if t < menor:
            menor = t

        # Erro corrigido: =+ substituido por +=.
        soma += t

    print(f"{maior:.1f}")
    print(f"{menor:.1f}")
    print(f"{soma/n:.2f}")


# PROBLEMA 6 - MAPA DE AREAS VERDES

def p06():
    """Conta as posicoes com vegetacao no mapa."""

    # Erro corrigido: parenteses nao fechado.
    n, m = map(int, input().split())

    mapa = []

    for i in range(n):
        linha = input().strip()
        mapa.append(linha)

    cont = 0

    # Erro corrigido: dimensoes dos lacos invertidas.
    for i in range(n):
        for j in range(m):

            # Erro corrigido: V deve ser maiusculo.
            if mapa[i][j] == "V":

                # Erro corrigido: incrementar com +=.
                cont += 1

    # Erro corrigido: variavel contagem inexistente.
    print(cont)


# PROBLEMA 7 - SISTEMA DE BIBLIOTECA

def disponivel(total, emp):
    """Verifica se existem exemplares disponiveis."""

    # Erro corrigido: faltavam dois pontos.
    # Emprestimos devem ser menores que o total.
    return emp < total


def p07():
    """Mostra os titulos dos livros disponiveis."""

    n = int(input())

    achou = False

    for i in range(n):
        titulo = input()
        total = int(input())
        emp = int(input())

        # Erro corrigido: argumentos estavam invertidos.
        if disponivel(total, emp):

            # Erro corrigido: imprimir titulo, nao total.
            print(titulo)
            achou = True

    # Erro corrigido: condicao estava invertida.
    if not achou:
        print("Nenhum livro disponível")


# PROBLEMA 8 - ROTAS DE ONIBUS

def ler_matriz(l, p):
    """Le a quantidade de passageiros por linha e parada."""

    mat = []

    # Erro corrigido: faltavam dois pontos.
    for i in range(l):
        linha = list(map(int, input().split()))
        mat.append(linha)

    return mat


def total_linha(v):
    """Soma os passageiros de uma linha de onibus."""

    s = 0

    for x in v:
        # Erro corrigido: usar += em vez de =+.
        s += x

    return s


def melhor(mat):
    """Identifica a linha com mais passageiros."""

    idx = 0
    maior = total_linha(mat[0])

    for i in range(1, len(mat)):
        t = total_linha(mat[i])

        # Erro corrigido: comparacao invertida.
        if t > maior:
            maior = t
            idx = i

    # Erro corrigido: numeracao das linhas inicia em 1.
    return idx + 1, maior


def p08():
    """Exibe a linha mais movimentada e seu total."""

    l, p = map(int, input().split())

    # Erro corrigido: parametros estavam invertidos.
    mat = ler_matriz(l, p)

    linha, total = melhor(mat)

    # Erro corrigido: variavel linhas nao existia.
    print(linha)
    print(total)


# MENU PRINCIPAL
# Permite executar os oito problemas separadamente.

if __name__ == "__main__":

    problemas = {
        "1": p01,
        "2": p02,
        "3": p03,
        "4": p04,
        "5": p05,
        "6": p06,
        "7": p07,
        "8": p08
    }

    print("=== MODULO 5 - PROGRAMAS CORRIGIDOS ===")
    print("1 - Consumo de agua")
    print("2 - Frete de entregas")
    print("3 - Qualidade do ar")
    print("4 - Controle de estacionamento")
    print("5 - Monitoramento climatico")
    print("6 - Mapa de areas verdes")
    print("7 - Sistema de biblioteca")
    print("8 - Rotas de onibus")

    escolha = input(
        "\nDigite o numero do problema (1 a 8): "
    ).strip()

    if escolha in problemas:
        print(
            "Digite os dados de entrada, um por linha, "
            "conforme o enunciado:"
        )
        problemas[escolha]()
    else:
        print("Opcao invalida. Escolha um numero de 1 a 8.")

