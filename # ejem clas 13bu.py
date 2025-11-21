
#ejem clas 13   bu

# Ejemplo 4.24 - Repaso de tablas de multiplicar

print("Repaso de tablas de multiplicar")

# El ninio elige la tabla que quiere repasar
tabla = int(input("Que tabla desea repasar (1 a 20): "))

# Verificamos que este dentro del rango
if tabla < 1 or tabla > 20:
    print("Numero de tabla no valido. Debe estar entre 1 y 20.")
else:
    aciertos = 0  # Contador de respuestas correctas

    # Ciclo para preguntar del 1 al 10
    for i in range(1, 11):
        respuesta = int(input(f"{tabla} x {i} = "))
        correcto = tabla * i

        if respuesta == correcto:
            print("Muy bien")
            aciertos += 1
        else:
            print(f"Incorrecto . La respuesta correcta es {correcto}")

    # Mostrar resultados
 
    print("Respuestas correctas:", aciertos)

    # Calificar segun la tabla 4.12
    if aciertos <= 5:
        print("Valoracion: Insuficiente")
    elif aciertos <= 7:
        print("Valoracion: Aceptable")
    elif aciertos <= 9:
        print("Valoracion: Sobresaliente")
    else:
        print("Valoracion: Excelente")
