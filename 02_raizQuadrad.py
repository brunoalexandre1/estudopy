# N = o numero que queremos tirar a raiz
# P = primo divisor de N, C = composto divisor de N
# MA, MG, MH =  medias aritimetica, geometrica, harmonica
# quero a raiz usando apenas as operações basicas
# numero maximo, 10.000 (100*100)

def decomposição(N):
    #decompor um numero em pelo menos 1 par
    primo = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101)
    resultado = []
    for primo in primo:
        if N%primo == 0:
            resultado.append(primo)
            resultado.append(int(N/primo))
            break

    if (resultado == []):
        resultado.append(1)
        resultado.append(N)

    return resultado

def medias(p, c):
    #conseguir a media aritimetica e harmonica
    MA = (p+c)/2
    MH =(2*p*c)/(p+c)
    return MA, MH

def binarySearch(MA, MH, N):
    #fazer a busca binaria entre MA e MH
    erro = 0.00000000001
    raiz = 1 

    if(MH *MH) == N:
        raiz = MH
    elif (MA *MA) == N:
        raiz = MA

    while abs(raiz*raiz - N) > erro:
        raiz = (MA+MH)/2
        if(raiz*raiz) > N:
            MA = raiz
        else:
            MH = raiz

    return raiz

N = int(input("======== calculadora de raiz quadrada ========\n(1) o numero deve ser maior que 0\n(2) o numero deve ser menor que dez mil\n(3) o numero deve ser inteiro\n(4) o resultado tem uma margem de erro de 10^-11\n(5) qual seu numero?\n\ndigite seu numero:"))

if ((N > 10000) or (N <= 0)):
    print("voce só tinha uma missão.")
else:
    dec = decomposição(N)
    medias = medias(*dec)
    raiz = binarySearch(*medias, N)
    print(f"\ndecomposição: {dec}\nmedias: {medias}\nraiz: {raiz}\n")


# e agora, um esclarecimento sobre oque usei, em minhas palavras:
#
# teorema fundamental da aritimética: todo numero natural diferente pode ser descrito de uma unica forma como o produto de primos.
#
# crivo de eratóstenes: para saber se um numero é primo, só precisamos verificar até a raiz dele.
#
# desigualdade das medias: MA >= MG >= MH;
# 
# busca binaria: cerca o alvo até o achar
#
# se todo N = P * C (C= 1 SE P for primo), podemos aplicar a desigualdade das media em P e C.
# a media geométrica é a raiz do produto de P e C, logo, é a raiz de N.
# então necessariamente a raiz de N esta entre MA e MH.
# então é só finalizar com uma busca binaria