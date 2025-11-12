import random

def pedirNumero(texto):
    error=True
    while error:
        error=False
        try:
            num=float(input(f"{texto}\n"))
        except ValueError:
            print("Valor no válido")
            error=True
    return num


# MAIN


op=0
opciones = ["1-Divisiones","2-Potencia","3-Rango","4-Listas","5-Salir"]
while op!=5:

    for opcion in opciones:
        print(opcion)

    op=int(pedirNumero(""))   

    if op==1:
        n1=pedirNumero("Dividendo")
        n2=pedirNumero("Divisor")

        while n2 < 0:
            n2=pedirNumero("No se puede dividir entre 0")

        print(f"Cociente: {n1//n2} Resto: {n1%n2}")
        print(f"Division con decimales: {n1/n2:.4}")

    elif op==2:
        n1=pedirNumero("Base")
        n2=int(pedirNumero("Exponente"))
        print(f"Resultado: {(n1**n2):.2f}")

    elif op==3:
        print("Introduce dos números enteros")
        n1=int(pedirNumero("Numero 1"))
        n2=int(pedirNumero("Numero 2"))
        if n1==n2:
            print("Son iguales")
        else:
            menor=n1 if n1<n2 else n2
            mayor=n2 if n1<n2 else n1
            print(f"{mayor} es mayor que {menor}")
            i = menor
            suma=0
            for i in range(mayor+1):
                suma+=i
            print(f"Suma: {suma}")

    elif op==4:
        n=int(pedirNumero("Introduce un tamaño para la lista"))

        while n <= 0:
            print("Tamaño no válido")

        lista1=[]
        lista2=[]
        lista3=[]

        for i in range(n):
            lista1.append(random.randint(0,25))
            lista2.append(random.randint(0,25))
            lista3.append(lista1[i] + lista2[i])

        print(f"Lista 1\n\t{lista1}")
        print(f"Lista 2\n\t{lista2}")
        print(f"Suma\n\t{lista3}")

    elif op==5:
        print("Adios")

    else:
        print("Opcion no válida")
    
