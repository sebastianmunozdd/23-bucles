
#ejem 9  bu

N = int(input("Ingrese el valor de N: "))
M = int(input("Ingrese el valor de M: "))

encontrado = False

for i in range(N, M + 1):
    if i % 9 == 0:
        print("El primer multiplo de 9 entre", N, "y", M, "es:", i)
        encontrado = True
        break

if not encontrado:
    print("No hay multiplos de 9 entre", N, "y", M)