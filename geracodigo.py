import random as rd
rd.seed()

def gerador_de_codigo():
    codigo = []
    n = rd.randint(1, 9)
    while len(codigo) < 9:
        if n not in codigo:
            codigo.append(n)
        n = rd.randint(1, 9)

    cont = 0
    cont2 = 0
    codigo_formatado = [[], [], []]
    while cont2 < 9:
        if cont2 == 3 or cont2 == 6:
            cont += 1
        codigo_formatado[cont].append(codigo[cont2])
        cont2 += 1

#    print(codigo, cont, cont2)
    return codigo_formatado


def transposicao(m):
    cont = 0
    cont2 = 0
    codigo_transposto = [[], [], []]
    while cont < len(codigo_transposto):
        codigo_transposto[cont].append(m[cont2][cont])
        if cont2 > 1:
            cont2 = 0
            cont += 1
        else:
            cont2 += 1
    return codigo_transposto


def muda_numero(x):
    if x < 9:
        x += 1
    else:
        x = 1
    return x


# Sonhei alto, mas me queimei no Sol :-;
#kkkkkkkkkkkkkkkkk
'''
def reset_jogo():
    global n1, n2, n3, n4, n5, n6, n7, n8, n9, c1, c2, c3, l1, l2, l3
    n1 = 1
    n2 = 1
    n3 = 1
    n4 = 1
    n5 = 1
    n6 = 1
    n7 = 1
    n8 = 1
    n9 = 1
    c1 = 0
    c2 = 0
    c3 = 0
    l1 = 0
    l2 = 0
    l3 = 0
    return n1, n2, n3, n4, n5, n6, n7, n8, n9, c1, c2, c3, l1, l2, l3
'''
