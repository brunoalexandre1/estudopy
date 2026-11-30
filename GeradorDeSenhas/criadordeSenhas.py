#desafio: gerar uma senha segura automaticamente.
#fonte : https://www.kaspersky.com.br/resource-center/threats/how-to-create-a-strong-password
#
# ela precisa ter uns 12 caracteres, ser dificil de advinhar, tipos diferentes de caracteres, memorizavel.
#
# para dificultar pro meu lado, vou ter que dar a opção de salvar a senha (e para resolver o problema dela precisar ser memorizavel).
#
#ele precisa: ver a memoria, adicionar manualmente, deletar senhas, total reset a memoria

import json
import random

print("----------GERADOR DE SENHAS----------\n\nbom dia, escolha uma das opções abaixo\n(1) Gerar Senha\n(2)ver memoria\n(3)deletar senha na memoria\n(4)resetar toda memoria\n")

while True:
    try:
        modo = int(input()) #1° entrada
        break
    except ValueError:
        print("entrada invalida. por favor, escolha uma opção valida")

def GeneratorPassword():
    site = input("associar senha gerada a qual site?")
    caracteres = "5eCayb!0mksY29I368L%*@Uw1&PluD$pZQVjzh#fR4KBHdFoJOciWMrSAGtNXEgv7xqTn"
    h = ""
    for i in range(13):
        i = random.choice(caracteres)
        h = h+i
    saida =  {site: h}
    with open('GeradorDeSenhas/memoria.json', 'a', encoding='utf-8') as memoria:
        json.dump(saida, memoria)
    return saida




senha = GeneratorPassword() #excluir dps
print(senha)