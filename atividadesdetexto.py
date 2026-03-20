
#1
with open('frutas.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write('Maçã\n')
    arquivo.write('Banana\n')
    arquivo.write('Laranja\n')
    arquivo.write('Uva\n')
    arquivo.write('Manga\n')

with open('frutas.txt', 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()
    print(conteudo)


#2
itens = []

while True:
    item = input("Digite um item (ou 'sair' para encerrar): ")
    if iten.lower() == 'sair'
    break
    itens.append(itens)

with open('compras.txt', 'w', encoding='utf-8') as arquivo:
    for item in itens:
        arquivo.write(item + '\n')

with open('compras.txt', 'r', encoding='utf-8') as arquivo:
    print("\nLista de compras:")
    for linha in arquivo:
        print(linha.strip())


#3
from datetime import datetime

anotacao = input("Digite sua anotação: ")

agora = datetime.now().strftime('%d/%m/%Y %H:%M')

with open('diario.txt', 'a', encoding='utf-8') as arquivo:
    arquivo.write(f"[{agora}] {anotacao}\n")

print("Anotação salva com sucesso!")


#4
linhas = 0
palavras = 0

with open('diario.txt', 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        linhas += 1
        palavras += len(linha.split())

print(f"Quantidade de linhas: {linhas}")
print(f"Quantidade de palavras: {palavras}") 

