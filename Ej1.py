import random

def pedirNumero(texto):
    error=True
    while error:
        try:
            error=False
            n=float(input(texto + "\n"))
        except ValueError:
            print("Introduce un valor válido")
            error=True
    return n


opciones = ["1-Divisiones","2-Potencia","3-Rango","4-Listas","5-Salir"]
op=0

while op!=5:
    
    for i in opciones:
        print(i)

    op = int(pedirNumero(""))

    if op==1:
        n1=pedirNumero("Dividendo")
        n2=pedirNumero("Divisor")
        if n2==0:
            print("No se puede dividir entre 0")
        else:
            print("Cociente: %d, resto: %d" % (n1//n2 , n1%n2))
            print("Con decimales: %.4f" % (n1/n2))

    elif op==2:
        n1=pedirNumero("Base")
        n2=int(pedirNumero("Exponente"))
        print(f"Resultado: {n1**n2:.2f}")

    elif op==3:
        print("Introduce dos números enteros")
        n1=int(pedirNumero("Numero 1"))
        n2=int(pedirNumero("Numero 2"))
        if n1>n2:
            limite=n1
            inicio=n2
        else:
            inicio=n1
            limite=n2
        print(f"{limite} mayor que {inicio}")
        suma=0
        i=inicio
        while i<=limite:
            suma+=i
            i+=1
        print(f"Suma: {suma}")

    elif op==4:
        n=int(pedirNumero("Tamaño de la lista"))
        while n<=0:
            n=int(pedirNumero("Valor no válido"))
        numeros1=[]
        numeros2=[]
        numeros3=[]
        for i in range(n):
            numeros1.append(random.randint(0,25))
            numeros2.append(random.randint(0,25))
            numeros3.append(numeros1[i]+numeros2[i])

        print(numeros1)
        print(numeros2)
        print(numeros3)

    elif op==5:
        print("Adios")

    else:
        print("Opcion no válida")




