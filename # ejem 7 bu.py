
#ejem 7  bu

pares = 0
impares = 0

numero = int(input("Ingrese un numero (0 para terminar): "))

while numero != 0:
    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1
    numero = int(input("Ingrese un numero (0 para terminar): "))

print("Cantidad de numeros pares:", pares)
print("Cantidad de numeros impares:", impares)