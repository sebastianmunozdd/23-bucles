
#ejem 1 bu

# Serie de Fibonacci hasta N usando while

# Entrada
N = int(input("Ingrese un numero N: "))

# Inicializacion
a, b = 0, 1

print("Serie de Fibonacci hasta", N, ":")

# Proceso con ciclo while
while a <= N:
    print(a, end=" ")
    a, b = b, a + b  # Avanzar en la serie

print()  # Salto de linea final