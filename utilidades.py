import os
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
    return lista2

def ArchivoTxt(lista2):
    nombre_archivo = "resultado.txt"
    if os.path.exists(nombre_archivo):
        print("El archivo ya existe. No haré nada.")
    else:
        with open(nombre_archivo, "w") as archivo:
            archivo.write("Lista de primos:\n")
        print("Archivo creado con éxito.")
    
    with open(nombre_archivo, "a") as archivo:
        for num in lista2:
            archivo.write(f"{num}\n")

def SintaxisSimpre(lista2):
    nombre_archivo = "resultado.txt"
    with open(nombre_archivo, "a"):
        pass
    

    with open(nombre_archivo, "r") as archivo:
        contenido = archivo.readlines() 
        existentes = [linea.strip() for linea in contenido]

    print("existentes ", existentes)

    for num in lista2:
        existentes.append(num)

    print(existentes)

    # with open(nombre_archivo, "a") as archivo:
    #     for num in existentes:
    #         archivo.write(f"{num}\n")