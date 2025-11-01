seguir = True

while seguir == True:
    print("\n=== MENÚ DE OPERACIONES CON MATRICES ===")
    print("1. Sumar matrices")
    print("2. Restar matrices")
    print("3. Multiplicar matrices")
    print("4. Determinante de una matriz")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4" and opcion != "5":
        print("Opción no válida. Intenta otra vez.")
    else:
        if opcion == "5":
            print("A salido del programa")
            seguir = False

        if opcion == "1" or opcion == "2":
            filas = input("Número de filas (1-4): ")
            columnas = input("Número de columnas (1-4): ")

            if filas.isdigit() and columnas.isdigit():
                filas = int(filas)
                columnas = int(columnas)

                if filas < 2 or filas > 4 or columnas < 2 or columnas > 4:
                    print("Error: Solo se permiten matrices de 2x2 hasta 4x4.")
                else:

                    A = []
                    print("\n--- Matriz A ---")
                    for i in range(filas):
                        fila = []
                        for j in range(columnas):
                            num = input(f"Ingrese A{i+1}{j+1}: ")
                            if num.replace("-", "").replace(".", "").isdigit():
                                fila.append(float(num))
                            else:
                                fila.append(0)
                                print("Valor inválido. Se usó 0 por defecto.")
                        A.append(fila)

                    B = []
                    print("\n--- Matriz B ---")
                    for i in range(filas):
                        fila = []
                        for j in range(columnas):
                            num = input(f"Ingrese B{i+1}{j+1}: ")
                            if num.replace("-", "").replace(".", "").isdigit():
                                fila.append(float(num))
                            else:
                                fila.append(0)
                                print("Valor inválido. Se usó 0 por defecto.")
                        B.append(fila)

                    print("\nMatriz A:")
                    for fila in A:
                        print(fila)
                    print("\nMatriz B:")
                    for fila in B:
                        print(fila)

                    if opcion == "1":
                        print("\nResultado de A + B:")
                        C = []
                        for i in range(filas):
                            fila = []
                            for j in range(columnas):
                                fila.append(A[i][j] + B[i][j])
                            C.append(fila)
                        for fila in C:
                            print(fila)

                    if opcion == "2":
                        print("\nResultado de A - B:")
                        C = []
                        for i in range(filas):
                            fila = []
                            for j in range(columnas):
                                fila.append(A[i][j] - B[i][j])
                            C.append(fila)
                        for fila in C:
                            print(fila)

                    if opcion == "3":
                        if columnas != filas:
                            print(
                                "\nError: Para multiplicar, las columnas de A deben ser iguales a las filas de B."
                            )
                        else:
                            print("\nResultado de A x B:")
                            C = []
                            for i in range(filas):
                                fila = []
                                for j in range(columnas):
                                    suma = 0
                                    for k in range(columnas):
                                        suma = suma + (A[i][k] * B[k][j])
                                    fila.append(suma)
                                C.append(fila)
                            for fila in C:
                                print(fila)
            else:
                print(
                    "Error: Debes ingresar números enteros para filas y columnas."
                )

        if opcion == "3":
            filasA = input("Filas de A (1-4): ")
            columnasA = input("Columnas de A (1-4): ")
            filasB = input("Filas de B (1-4): ")
            columnasB = input("Columnas de B (1-4): ")

            if filasA.isdigit() and columnasA.isdigit() and filasB.isdigit(
            ) and columnasB.isdigit():
                filasA = int(filasA)
                columnasA = int(columnasA)
                filasB = int(filasB)
                columnasB = int(columnasB)

                if filasA < 1 or filasA > 4 or columnasA < 1 or columnasA > 4 or filasB < 1 or filasB > 4 or columnasB < 1 or columnasB > 4:
                    print("Error: Solo se permiten matrices de 1x1 hasta 4x4.")
                else:
                    if columnasA != filasB:
                        print(
                            "\nError: Para multiplicar, las columnas de A deben ser iguales a las filas de B."
                        )
                    else:

                        A = []
                        print("\n--- Matriz A ---")
                        for i in range(filasA):
                            fila = []
                            for j in range(columnasA):
                                num = input(f"Ingrese A{i+1}{j+1}: ")
                                if num.replace("-", "").replace(".",
                                                                "").isdigit():
                                    fila.append(float(num))
                                else:
                                    fila.append(0)
                                    print(
                                        "Valor inválido. Se usó 0 por defecto."
                                    )
                            A.append(fila)

                        B = []
                        print("\n--- Matriz B ---")
                        for i in range(filasB):
                            fila = []
                            for j in range(columnasB):
                                num = input(f"Ingrese B{i+1}{j+1}: ")
                                if num.replace("-", "").replace(".",
                                                                "").isdigit():
                                    fila.append(float(num))
                                else:
                                    fila.append(0)
                                    print(
                                        "Valor inválido. Se usó 0 por defecto."
                                    )
                            B.append(fila)

                        print("\nResultado de A x B:")
                        C = []
                        for i in range(filasA):
                            fila = []
                            for j in range(columnasB):
                                suma = 0
                                for k in range(columnasA):
                                    suma = suma + (A[i][k] * B[k][j])
                                fila.append(suma)
                            C.append(fila)

                        for fila in C:
                            print(fila)
            else:
                print("Error: Ingresa solo números enteros válidos (1 a 4).")

        if opcion == "4":
            n = input("Tamaño de la matriz cuadrada (2-4): ")

            if n.isdigit():
                n = int(n)
                if n < 2 or n > 4:
                    print(
                        "Error: Solo se puede calcular determinante de 2x2 hasta 4x4."
                    )
                else:
                    M = []
                    print("\n--- Matriz M ---")
                    for i in range(n):
                        fila = []
                        for j in range(n):
                            num = input(f"Ingrese M{i+1}{j+1}: ")
                            if num.replace("-", "").replace(".", "").isdigit():
                                fila.append(float(num))
                            else:
                                fila.append(0)
                                print("Valor inválido. Se usó 0 por defecto.")
                        M.append(fila)

                    print("\nMatriz M:")
                    for fila in M:
                        print(fila)

                    if n == 2:
                        det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
                    if n == 3:
                        det = (M[0][0] * M[1][1] * M[2][2] +
                               M[0][1] * M[1][2] * M[2][0] +
                               M[0][2] * M[1][0] * M[2][1] -
                               M[0][2] * M[1][1] * M[2][0] -
                               M[0][1] * M[1][0] * M[2][2] -
                               M[0][0] * M[1][2] * M[2][1])
                    if n == 4:
                        det = 0
                        for c in range(4):
                            sub = []
                            for i in range(1, 4):
                                fila = []
                                for j in range(4):
                                    if j != c:
                                        fila.append(M[i][j])
                                sub.append(fila)
                            subdet = (sub[0][0] * sub[1][1] * sub[2][2] +
                                      sub[0][1] * sub[1][2] * sub[2][0] +
                                      sub[0][2] * sub[1][0] * sub[2][1] -
                                      sub[0][2] * sub[1][1] * sub[2][0] -
                                      sub[0][1] * sub[1][0] * sub[2][2] -
                                      sub[0][0] * sub[1][2] * sub[2][1])
                            signo = 1
                            if c % 2 != 0:
                                signo = -1
                            det = det + signo * M[0][c] * subdet

                    print("\nLa respuesta es:", det)
            else:
                print("Error: Ingresa un número entero válido.")
