
#ejem   5  bu

n = int(input("Ingrese un numero entero: "))
invertido = 0
original = n

while n != 0:
    digito = n % 10
    invertido = invertido * 10 + digito
    n = n // 10

print(f"El numero invertido de {original} es: {invertido}")