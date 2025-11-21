
#ejem clas 8 bu

# Ejemplo 4.9 - Serie: 1, 3, 5, 7, 9, 11 Usando la estructura Haga-MientrasQue 

n = int(input("Ingrese la cantidad de terminos: "))

numero = 1
contador = 1

while True:
    print(numero)
    numero = numero + 2
    contador = contador + 1

    if contador > n:   # condicion de salida
        break