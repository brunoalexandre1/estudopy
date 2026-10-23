import random
lim_max = 100000 #1 milhão
lim_min = -100000 # 1 milhão
tent = 0
alvo0 = random.randint(lim_min, lim_max)
alvo = int(alvo0)
tpr = 0 #tentativas por rodada
media = 0

for a in range (10000):
    tpr = 0
    lim_max = 100000 #1 milhão
    lim_min = -100000 # -1 milhão
    tent = 0
    alvo0 = random.randint(lim_min, lim_max)
    alvo = int(alvo0)

    
    while tent != alvo:
        tent = random.randint(lim_min, lim_max)
        if (tent > alvo):
            lim_max = tent-1
            tpr = tpr +1
        else:
            lim_min = tent+1
            tpr = tpr+1
    media = media + (tpr/10000)


print(f"tentativa media: {media}")
#sla que isso mas ficou daora.
#ele é uns 34% menos eficiente que uma busca binaria.
#mas eu gostei de fazer isso