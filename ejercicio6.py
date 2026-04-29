import random

class RedNeuronalSimple:
    def __init__(self):
        
        self.peso1 = random.uniform(-1, 1)
        self.peso2 = random.uniform(-1, 1)
        self.bias = random.uniform(-1, 1)

    def activacion(self, x):
        return 1 if x >= 0 else 0

    def clasificar(self, caracteristica1, caracteristica2):
        suma = (caracteristica1 * self.peso1) + (caracteristica2 * self.peso2) + self.bias
        
        salida = self.activacion(suma)

        if salida == 1:
            return "Perro"
        else:
            return "Gato"

red = RedNeuronalSimple()

print("RED NEURONAL")

imagen1 = (0.9, 0.8) 
imagen2 = (0.2, 0.3)  

print("\nImagen 1 (datos):", imagen1)
print("Clasificación:", red.clasificar(*imagen1))

print("\nImagen 2 (datos):", imagen2)
print("Clasificación:", red.clasificar(*imagen2))
