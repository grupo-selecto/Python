def contar_palabras(texto):
    palabras={}
    texto=texto.lower()
    for i in range(len(texto.split(" "))):
        palabra=texto.split(" ")[i]
        if palabras.__contains__(palabra):
            palabras[palabra]+=1
        else:
            palabras[palabra]=1
    return palabras

def estadisticas_texto(texto):
    palabras=texto.split()
    totalPalabras=len(palabras)
    masLarga=""
    suma=0
    for i in range(totalPalabras):
        suma += len(palabras[i])
        masLarga = palabras[i] if len(masLarga) < len(palabras[i]) else masLarga


print(contar_palabras("hola,. hola, hola. hola Hola que tal"))