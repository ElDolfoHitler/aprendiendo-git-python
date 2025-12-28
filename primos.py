import utilidades as ut

lista = []

tam = int(input("dame el tamanio: "))
for i in range(tam):
    x = int(input("dame un numero: "))
    lista.append(x)

lista2 = ut.utilidades(lista)

ut.SintaxisSimpre(lista2)