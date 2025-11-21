
#ejem clas 5 bu

# Programa para contar las cifras de un numero positivo
# y calcular la suma de esas cifras

numero = int(input("Ingrese un numero entero: "))

if numero > 0:
    # Convertimos el numero a texto para contar sus cifras
    texto = str(numero)
    cantidad_cifras = len(texto)

    # Sumamos las cifras una por una
    suma = 0
    for cifra in texto:
        suma = suma + int(cifra)

    print("El numero tiene", cantidad_cifras, "cifras.")
    print("La suma de las cifras es:", suma)

else:
    print("El numero no es positivo.")
