
#ejem clas 10 bu

# Ejemplo 4.11 - Calcular el factorial de un numero entero

numero = int(input("Ingrese un numero entero: "))

if numero < 0:
    print("Los numeros negativos no tienen factorial.")
else:
    factorial = 1

    # Si el numero es mayor que 0, calculamos su factorial
    for i in range(1, numero + 1):
        factorial = factorial * i

    print("El factorial de", numero, "es:", factorial)