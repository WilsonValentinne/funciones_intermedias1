# 1. Actualizar valores en diccionarios y listas
matriz = [ [10, 15, 20], [3, 7, 14] ]
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

print(matriz[1][0])
matriz [1][0] = 6
print (matriz[1][0])

#2. Iterar a través de una lista de diccionarios
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

print (cantantes[0]["nombre"])
cantantes[0]["nombre"] = "Enrique Martin Morales"
print (cantantes[0]["nombre"] )

print (ciudades ["México"][2])
ciudades ["México"][2] = "Monterrey"
print (ciudades["México"][2])

print (coordenadas [0]["latitud"])
coordenadas [0]["latitud"] = "9.9355431"
print (coordenadas[0]["latitud"])

# 3. Obtener valores de una lista de diccionarios
def iterarDiccionario(lista):
    for i in lista:
        pares = []
        for llave, valor in i.items():
            pares.append(f"{llave} - {valor}")
        print (pares)
        
        
#iterarDiccionario (cantantes)
# metodo 1
for i in cantantes:
    print (i)
    for llave, valor in i.items():
        print(llave,valor)
        
#metodo 2
for i in cantantes:
    #print(i)
    pares = []
    for llave, valor in i.items():
        pares.append (f"{llave} - {valor}")
    print (", ".join(pares))
    

def iterarDiccionario2(llave, lista):
    for i in lista:
        print(i[llave])
    

# 4. Iterar a través de un diccionario con valores de lista
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

def iterarInformacion(diccionario):
    for llave, valor in diccionario.items():
        print (f"{len(diccionario)} {llave,upper()}")
        for i in valor:
            print(i)
        
