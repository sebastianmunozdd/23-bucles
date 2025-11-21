
#ejem 9  bu

n = int(input("Ingrese un numero entero: "))

for i in range(n, -1, -1):
    if i % 7 == 0 and i != 0:
        print(i, "Alerta multiplo de 7")
    else:
        print(i)