def media_c(lista):
    media = sum(lista) / len(lista)
    return media

def tabuada(numero):
    for i in range(1, 11):
        print(f'{numero} x {i} = {numero * i}')

def valor_lista(lista_refe, refe):
    lista_maior = []
    for i in lista_refe:
        if i > refe:
            lista_maior.append(i)
    return lista_maior