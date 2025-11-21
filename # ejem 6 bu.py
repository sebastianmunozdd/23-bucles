
#ejem 6  bu

clave_correcta = "python123"
intentos = 0

while intentos < 3:
    clave = input("Ingrese la clave: ")
    if clave == clave_correcta:
        print("Acceso permitido")
        break
    else:
        print("Clave incorrecta")
        intentos = intentos + 1

if intentos == 3:
    print("Acceso denegado")