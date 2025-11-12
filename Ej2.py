import string


def contar_palabras (texto):
    frecuencia={}
    sinPuntuacion=""
    texto=texto.lower().strip()
    for frag in texto:
        if frag not in string.punctuation:
            if frag == ' ' and sinPuntuacion.endswith(' '):
                sinPuntuacion=sinPuntuacion
            else:
                sinPuntuacion+=frag
        else:
            sinPuntuacion+=" "
    palabras = sinPuntuacion.split(" ")
    for palabra in palabras:
        if palabra.__contains__("\n"):
            for frag in palabra.split("\n"):
                palabras.append(frag)
        else:
            if frecuencia.__contains__(palabra.strip()):
                frecuencia[palabra.strip()]+=1
            else:
                frecuencia[palabra.strip()]=1
    return frecuencia

def estadisticas_texto(texto):
    totalPalabras=0
    longitudTotal=0
    masLarga=""
    masFrecuente=""
    n=0
    frecuencia=contar_palabras(texto)
    for item in frecuencia:
        totalPalabras+=frecuencia[item]
        longitudTotal+=len(item)
        if len(item)>len(masLarga):
            masLarga=item
        if frecuencia[item]>n:
            n=frecuencia[item]
            masFrecuente=item
    longitudMedia=longitudTotal//len(frecuencia)

    return (totalPalabras,longitudMedia,masLarga,masFrecuente)



# MAIN


try:
    with open(input("Introduce el nombre de un archivo de texto\n"),"r") as archivo:
        texto=archivo.read()
        print("Palabras y su frecuencia")
        print(contar_palabras(texto))
        stats=estadisticas_texto(texto)
        print(f"Numero total de palabras: {stats[0]}; Longitud media: {stats[1]}; Palabra más larga: \"{stats[2]}\"; Palabra más frecuente: \"{stats[3]}\"")
except FileNotFoundError:
    print("El archivo no existe")