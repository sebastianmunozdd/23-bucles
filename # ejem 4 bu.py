
#ejem 4 bu

while True:
    print("1. Sumar")
    print("2. Restar")
    print("3. Salir")

    op = input("Opcion: ")

    if op == "1":
        a = float(input("Numero 1: "))
        b = float(input("Numero 2: "))
        print("Resultado:", a + b)

    elif op == "2":
        a = float(input("Numero 1: "))
        b = float(input("Numero 2: "))
        print("Resultado:", a - b)

    elif op == "3":
        print("Adios")
        break

    else:
        print("Opcion invalida")