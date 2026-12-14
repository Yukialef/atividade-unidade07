lista = []
num = int(input('quantos números quer adicionar?'))
for i in range(num):
  valor = int(input('digite o número: '))
  lista.append(valor)
print(lista)
def valor2(lista):
  return min(lista)
print(valor2(lista))