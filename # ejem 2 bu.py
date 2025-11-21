
#ejem 2 bu

# Determinar si un numero es primo usando for

# Entrada
n = int(input("Ingrese un numero entero mayor que 1: "))

# Verificacion de numero primo
es_primo = True  # Suponemos que es primo

for i in range(2, n):
    if n % i == 0:
        es_primo = False
        break  # No es primo, salimos del ciclo

# Salida
if es_primo:
    print(f"{n} es un numero primo.")
else:
    print(f"{n} NO es un numero primo.")