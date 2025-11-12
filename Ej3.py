def pide_entero_positivo(texto):
    error=True
    while error or n<0:
        try:
            error=False
            n=int(input(f"{texto}\n"))
            if n<0:
                print("Valor no válido")
        except ValueError:
            print("Valor no válido")
            error=True
    return n


def comprueba_isbn(isbn):
    isbnLimpio=""
    ex=[' ','-']
    for i in range(len(isbn)):
        if isbn[i] not in ex:
            if not isbn[i].isdigit() and i != len(isbn)-1:
                return False
            isbnLimpio+=isbn[i]
    return len(isbnLimpio)==10


def pide_libro():
    titulo = input("Introduce el título del libro\n")
    autor = input("Introduce el autor del libro\n")
    isbn = input("Introduce el ISBN del libro\n")
    while (not comprueba_isbn(isbn)):
        isbn = input("Introduce un ISBN válido\n")
    paginas = pide_entero_positivo("Introduce el número de páginas")
    return (titulo,autor,isbn,paginas)


def mostrar_libreria(lista):
    if len(lista)>0:
        print(f"|{"Titulo":<20.20}|{"Autor":<20.20}|{"ISBN":<11}|{"Paginas":<10}|")
        for libro in lista:
            for i in range(70):
                print("-",end="")
            print()
            print(f"|{libro["titulo"]:>20.20}|{libro["autor"]:>20.20}|{libro["isbn"]:>11}|{libro["paginas"]:>10}|")
        print()
    else:
        print("La librería está vacía\n")


def leer_archivo(archivo):
    lista=[]
    with open(archivo,"r") as fr:
        for lectura in fr:
            linea = lectura.split("|")
            if len(linea)==4 and comprueba_isbn(linea[2]) and linea[3].isdigit:
                libro = {"titulo":linea[0],"autor":linea[1],"isbn":linea[2],"paginas":int(linea[3])}
                lista.append(libro)  
             
    return lista


def escribir_archivo(archivo,lista):
    if len(lista)>0:
        with open(archivo,"w") as fw:
            for libro in lista:
                fw.write(f"{libro["titulo"]}|{libro["autor"]}|{libro["isbn"]}|{libro["paginas"]}\n")


# MAIN


archivo="libros.txt"
lista=[]
try:
    lista=leer_archivo(archivo)
except FileNotFoundError:
    print()
op=0
opciones = ["1-Añadir libro","2-Mostrar lista","3-Eliminar libro","4-Salir"]

while op!=4:
    for o in opciones:
        print(o)

    op=pide_entero_positivo("")

    if op==1:
        datos = pide_libro()
        libro = {"titulo":datos[0],"autor":datos[1],"isbn":datos[2],"paginas":datos[3]}
        lista.append(libro)

    elif op==2:
        mostrar_libreria(lista)
    # ISBN para copiar 1234567890
    elif op==3:
        j=0
        indices=[]
        titulo = input("Introduce el titulo a borrar\n")
        mod=0
        for i in range(len(lista)):
            if lista[i-mod]["titulo"]==titulo:
                j+=1
                del lista[i-mod]
                mod+=1
        print("No se han encontrado coincidencias" if j==0 else f"Se han eliminado {j} libros")

    elif op==4:
        print("Adios")

    else:
        print("Opción no válida")

escribir_archivo(archivo,lista)
