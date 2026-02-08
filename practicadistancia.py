'''
Crear un programa que me pida los datos de dos puntos x1, x2 como punto 1 y y1, y2 como punto 2
para poder sacar el resultado que es una linea recta entre dos puntos 
'''

import math
x1 = int(input("Ingrese el valor de x1: "))
y1 = int(input("Ingrese el valor de y1: "))
x2 = int(input("Ingrese el valor de x2: "))
y2 = int(input("Ingrese el valor de y2: "))
distancia = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
print("La distancia entre los puntos es: ", distancia)


