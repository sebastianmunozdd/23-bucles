
#ejem 8  bu

n = int(input("Ingrese un numero entero mayor que 0: "))

suma = 0

for i in range(1, n + 1):
    suma = suma + 1 / i

print("La suma de la serie es:", suma)