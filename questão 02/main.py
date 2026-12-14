lista = []
num = int(input('quantos números quer adicionar?'))
for i in range(num):
  valor = int(input('digite o número: '))
  lista.append(valor)
n = int(input('quantos primeiros números quer mostrar?'))
def valor2(lista, n):
  lista2 = lista[:n]
  return lista2
print(valor2(lista, n))
