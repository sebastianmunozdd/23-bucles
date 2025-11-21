
#ejem 3 bu

# Suma continua hasta ingresar 0
# Solo suma los numeros positivos

suma = 0

while True:
    num = int(input("Ingrese un numero (0 para terminar): "))
    
    if num == 0:
        break  # Termina el ciclo
    
    if num < 0:
        continue  # Ignora los negativos
    
    suma += num  # Suma los positivos

print("La suma total de los numeros positivos es:", suma)