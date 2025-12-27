def utilidades(lista):
    lista2 = []
    for num in lista:
        cont = 0
        for i in range(1, num + 1):
            if num % i == 0:
                cont += 1
        if cont == 2:
            lista2.append(num)

    print(lista2)