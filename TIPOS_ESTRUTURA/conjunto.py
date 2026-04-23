conjunto_a = {1,2,3,4}
conjunto_b = {5,6,3,2}

#união (juntar dois conjuntos)

uniao = conjunto_a | conjunto_b
print(uniao)

#intersecção (juntar elementos em comum)

inter = conjunto_a & conjunto_b

print(inter)


#diferença (elementos que estão no conjunto A e nao estao no conjunto B)
difer = conjunto_a - conjunto_b

print(difer)


#diferença simetrica (elementos que estão em ambos não são exibidos)
difer_sim = conjunto_a ^ conjunto_b

print(difer_sim)