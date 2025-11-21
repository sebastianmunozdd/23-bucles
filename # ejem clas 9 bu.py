
#ejem clas 9 bu

# Ejemplo 4.10 - Encuesta de preferencia entre Android e iOS

# Pedir la cantidad de estudiantes
cantidad = int(input("Ingrese la cantidad de estudiantes: "))

# Contadores de votos
votos_android = 0
votos_ios = 0

# Hacer la encuesta
for i in range(cantidad):
    codigo = input("\nIngrese el codigo del estudiante: ")
    voto = input("Ingrese su eleccion (Android / iOS): ")

    # Convertimos a minusculas para evitar errores por mayusculas
    voto = voto.lower()

    # Contar segun la opcion elegida
    if voto == "android":
        votos_android += 1
    elif voto == "ios":
        votos_ios += 1
    else:
        print("Opcion no valida, no se contara el voto.")

# Mostrar resultados
print("\n--- Resultados de la encuesta ---")
print("Votos por Android:", votos_android)
print("Votos por iOS:", votos_ios)

# Determinar la plataforma ganadora
if votos_android > votos_ios:
    print("La plataforma elegida es: ANDROID")
elif votos_ios > votos_android:
    print("La plataforma elegida es: iOS")
else:
    print("Empate en los votos. Se debera usar otro mecanismo de eleccion.")