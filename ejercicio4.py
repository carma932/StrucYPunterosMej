def primo(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

lista = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]

primos = []
compuestos = []

for num in lista:
    if primo(num):
        primos.append(num)
    else:
        compuestos.append(num)

print("Primos ", primos)
print("Compuestos ", compuestos)
