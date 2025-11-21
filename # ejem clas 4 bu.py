
#ejem clas 4 bu

# Programa para saber cuantos estudiantes aprobaron y reprobaron y cual fue el promedio del grupo

cantidad = int(input("Cuantos estudiantes hay en el grupo? "))

aprobados = 0
reprobados = 0
suma_notas = 0

for i in range(cantidad):
    codigo = input("Ingrese el codigo del estudiante: ")
    nota = float(input("Ingrese la nota del estudiante: "))

    # Sumar la nota para luego sacar el promedio
    suma_notas = suma_notas + nota

    # Verificar si aprobo o reprobo
    if nota >= 3.0:
        aprobados = aprobados + 1
    else:
        reprobados = reprobados + 1

# Calcular promedio del grupo
promedio = suma_notas / cantidad

print("\nResultados:")
print("Aprobados:", aprobados)
print("Reprobados:", reprobados)
print("Promedio del grupo:", promedio)

