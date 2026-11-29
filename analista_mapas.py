# Analista de Mapas - atividade de Pensamento Computacional
linhas = int(input('Qtd de linhas: '))
colunas = int(input('Qtd de colunas: '))

mapa = []
for i in range(linhas):
    while True:
        texto = input(f'Digite a linha {i}: ')
        if len(texto) == colunas and all(c in '.#A' for c in texto):
            mapa.append(list(texto))
            break
        print(f'Linha inválida. Digite exatamente {colunas} símbolos: ., # ou A.')

arvores = obstaculos = livres = 0
maior = -1
linha_maior = -1
arvores_borda = []

for i in range(linhas):
    cont = 0  # Número de árvores apenas da linha atual
    for j in range(colunas):
        if mapa[i][j] == 'A':
            arvores += 1
            cont += 1
            # Uma célula pertence à borda se estiver na primeira/última linha ou coluna.
            if i == 0 or i == linhas - 1 or j == 0 or j == colunas - 1:
                arvores_borda.append((i, j))
        elif mapa[i][j] == '#':
            obstaculos += 1
        else:
            livres += 1
    if cont > maior:
        maior = cont
        linha_maior = i

print(f'Árvores: {arvores}')
print(f'Obstáculos: {obstaculos}')
print(f'Livres: {livres}')
print(f'Linha com mais árvores: {linha_maior}')

total_celulas = linhas * colunas
percentual = (arvores / total_celulas) * 100 if total_celulas else 0
print(f'Percentual de árvores: {percentual:.2f}%')
if percentual < 20:
    classificacao = 'Pouco arborizado'
elif percentual <= 50:
    classificacao = 'Arborização média'
else:
    classificacao = 'Muito arborizado'
print(f'Classificação: {classificacao}')

print('Árvores nas bordas:')
if arvores_borda:
    for i, j in arvores_borda:
        print(f'({i}, {j})')
else:
    print('Nenhuma árvore na borda')
