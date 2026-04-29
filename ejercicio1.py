import random

matriz = []

for i in range(5):
    fila = []
    for j in range(5):
        fila.append(random.randint(1, 100))
    matriz.append(fila)

for fila in matriz:
    print(fila)

