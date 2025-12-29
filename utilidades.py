import os
def utilidades(lista):
    lista2 = []
    for num in lista:
        cont = 0
        for i in range(1, int(num) + 1):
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

def ArchivoLectura():
    lista = [2, 3, 3, 5, 7, 8, 10, 11, 11, 11, 12, 13, 17, 10]
    nombreArchivo = "archivoDeLectura"
    with open(nombreArchivo, "a") as archivo:
        for num in lista:
            archivo.write(f"{num}, ")

def LeerArchvo():
    nombreArchivo = "archivoDeLectura"
    with open(nombreArchivo, "r") as archivo:
        contenido = archivo.read()

    print(contenido)

    lista_strings = contenido.split(',')

    lista_numeros = [int(n.strip()) for n in lista_strings if n.strip().isdigit()]

    return lista_numeros


def SintaxisSimpre(lista2):
    nombre_archivo = "resultado.txt"
    with open(nombre_archivo, "a"):
        pass

    with open(nombre_archivo, "r") as archivo:
        contenido = archivo.readlines()
        existentes = []
        for linea in contenido:
            limpio = linea.strip()
            if limpio.isdigit():
                existentes.append(int(limpio))

    for num in lista2:
        existentes.append(num)

    lista_final = sorted(list(set(existentes)))


    print("mensaje en rama azul", lista_final)
    print("mensaje desde la rama roja", lista_final)

    with open(nombre_archivo, "w"):
        pass

    with open(nombre_archivo, "a") as archivo:
        for num in lista_final:
            archivo.write(f"{num}\n")