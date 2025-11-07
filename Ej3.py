# a) Realiza la función pide_entero_positivo que pida un dato entero y positivo al
# usuario, si no es entero positivo vuelve a pedirlo hasta que sea correcto. Devuelve
# dicho dato.

def pide_entero_positivo():
    while error or n<0:
        try:
            error=False
            n=int(input("Introduce un número entero positivo"))
        except ValueError:
            error=True
# b) Realiza un función comprueba_isbn a la cual se le pasa un string y hace una
# comprobación sencilla del isbn de 10 digitos teniendo en cuenta las siguientes
# tareas:
# Elimina guiones o espacios si los tuviera.
# El string resultante debe ser de tamaño 10.
# Todos los caracteres son dígitos salvo el último que puede ser dígito o ‘X’.
# Devuelve True o False según sea o no válido el ISBN.


def comprueba_isbn(isbn):
    isbnLimpio=""
    ex=[' ','-']
    print(len(isbn))
    for i in range(len(isbn)):
        if isbn[i] not in ex:
            if not isbn[i].isdigit() and i != len(isbn)-1:
                return False
            isbnLimpio+=isbn[i]
    return len(isbnLimpio)==10



# c) Realiza una función denominada pide_libro que pide datos de un libro al
# usuario. Pedirá:
# Titulo (str), Autor (str), ISBN (comprobándolo y volviéndolo a pedir si no es
# valido), Nº de páginas (Usa pide_entero_positivo).
# Devuelve una tupla compuesta por los elementos anteriores.


def pide_libro():
    titulo=input("Introduce el título del libro")
    autor=input("Introduce el autor del libro")
    isbn=input("Introduce el ISBN del libro")
    while(not comprueba_isbn(isbn)):
        isbn=input("Introduce un ISBN válido")
    paginas=pide_entero_positivo()
    return (titulo,autor,isbn,paginas)

# d) En el programa principal crea una lista vacía y luego plantea un menú con las
# opciones:
# Añadir Libro. Pide los datos de un libro y los añade a la lista.
# Mostrar lista: Muestra la lista completa de elementos. Cada campo de un
# libro en una columna distinta. Todo bien alineado.
# Eliminar elemento de la lista. Se elimina por título. Si hay varios con el
# mismo título se eliminan todos.
#  Debe tener persistencia de datos, al final del programa (solo al finalizarlo) guarda
# los datos en un archivo y los lee al volver a ejecutarse

lista=[]
opciones=["1-Añadir libro","2-Mostrar lista","3-Eliminar libro","4-Salir"]
for o in opciones:
    print(o)
op=pide_entero_positivo()
if op==1:
    datos=pide_libro()
    lista.append(libro1 = {"titulo":datos[0],"autor":datos[1],"isbn":datos[2],"paginas":datos[3]})
elif op==2:

elif op==3:

elif op==4:

else:
    print("Opción no válida")
