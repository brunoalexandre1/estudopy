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
caminho =  '03_GeradorDeSenhas/memoria.json'
dados = {}

vermelho = "\033[31m"
verde = "\033[32m"
azul = "\033[34m"
reset = "\033[0m"

try:
    with open(caminho, 'r', encoding='utf-8') as memoria:
       i = json.load(memoria)
except:
    with open(caminho, 'w', encoding='utf-8') as memoria:
       i = json.dump(dados, memoria, ensure_ascii=False, indent=4)

def GeneratorPassword():
    site = input("associar senha ao: ")
    caracteres = "5eCayb!0mksY29I368L%*@Uw1&PluD$pZQVjzh#fR4KBHdFoJOciWMrSAGtNXEgv7xqTn"
    h = ""
    for i in range(13):
        i = random.choice(caracteres)
        h = h+i
    saida =  {site: h}
    with open(caminho, 'r', encoding='utf-8') as memoria:
        dados = json.load(memoria)
        dados[site] = {"nome": site, "infos": h}
    with open(caminho, "w", encoding= 'utf-8') as memoria: #fiz magia negra nisso, mas deu certo
        json.dump(dados, memoria, ensure_ascii=False, indent=4) #não mexer
    print(f"{verde}senha gerada e associada ao site{reset}")
    return saida

def ViewPassword():
    with open(caminho, "r", encoding='utf-8') as memoria:
        dados = json.load(memoria)
        print("     memoria\n   site | senha")
        for nome, infos in dados.items():
            print(f"{infos ['nome']} | {infos ['infos']}")

def DeletaAPrrToda():
     confirma = input(f"{vermelho}tem certeza?{reset} (S/N)\nTodos seu dados serão excluidos\n").upper()
    
     if(confirma == "S"):
         with open(caminho, "w", encoding='utf-8') as memoria:
             json.dump({}, memoria)
             print("dados apagados")
     elif(confirma == "N"):
         print("operação cancelada")
     else: print(f"{vermelho}resposta desconhecida{reset}")

def DeleteSite():
    nome = input("site a ser excluido: ")
    with open(caminho, "r", encoding='utf-8') as memoria:
        dados = json.load(memoria)

    with open(caminho, "w", encoding='utf-8') as memoria:
        try:
            dados.pop(nome)
            json.dump(dados, memoria, ensure_ascii=False, indent=4)
        except:
            print(f"{vermelho}site não encontrado\nfavor verificar memoria{reset}")    

def updatePassword():
    nome = input("site: ")
    newsenha = input("senha nova: ")
    with open(caminho, "r", encoding='utf-8') as memoria:
        dados = json.load(memoria)

    with open(caminho, "w", encoding='utf-8') as memoria:
        try:
            dados[nome]["infos"] = newsenha
            json.dump(dados, memoria, ensure_ascii=False, indent=4)
        except:
            print(f"{vermelho}site não encontrado{reset}")    

def addmanual():
    nome = input("site: ")
    senha = input("senha : ")
    with open(caminho, "r", encoding='utf-8') as memoria:
        dados = json.load(memoria)
    with open(caminho, "w", encoding='utf-8') as memoria:
        dados[nome] = {"nome": nome, "infos": senha}
        json.dump(dados, memoria, ensure_ascii=False, indent=4)

while True: #menu
    print(f"\n\n\n----------{azul}GERADOR DE SENHAS{reset}----------\n\nbom dia, escolha uma das opções abaixo\n(1)Gerar Senha\n(2)ver memoria\n(3)adicionar site e senha manualmente\n(4)deletar site na memoria\n(5)troca senha de site\n(6)resetar toda memoria\n")

    try:
        modo = int(input())
    except ValueError:
        print(f"{vermelho}entrada invalida. por favor, escolha uma opção valida{reset}")

    match modo:
        case 1:
            GeneratorPassword()
        case 2:
            ViewPassword()
        case 3:
            addmanual()
        case 4:
            DeleteSite()
        case 5:
            updatePassword()
        case 6:
            DeletaAPrrToda()
        case _:
            print(f"{vermelho}opção invalida{reset}\n\n\n")
