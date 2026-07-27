# Función para completar una matriz
def completar_matriz(matriz, num_matriz):
    print(f"\nIngrese la matriz {num_matriz}:")

    for i in range(2):
        for j in range(3):
            matriz[i][j] = int(input(f"Ingrese valor [{i}][{j}]: "))

# Función para mostrar una matriz
def mostrar_matriz(matriz, nombre):
    print(f"\n{nombre}")

    for i in range(2):
        for j in range(3):
            print(matriz[i][j], end=" ")
        print()

# Función para sumar matrices
def sumar_matriz(matriz1, matriz2, resultado):
    for i in range(2):
        for j in range(3):
            resultado[i][j] = matriz1[i][j] + matriz2[i][j]

# Función para restar matrices
def restar_matriz(matriz1, matriz2, resultado):
    for i in range(2):
        for j in range(3):
            resultado[i][j] = matriz1[i][j] - matriz2[i][j]

# Función para multiplicar elemento por elemento
def producto_matriz(matriz1, matriz2, resultado):
    for i in range(2):
        for j in range(3):
            resultado[i][j] = matriz1[i][j] * matriz2[i][j]


# Programa principal
def main():

    matriz1 = [[0 for _ in range(3)] for _ in range(2)]
    matriz2 = [[0 for _ in range(3)] for _ in range(2)]
    resultado = [[0 for _ in range(3)] for _ in range(2)]

    completar_matriz(matriz1, 1)
    completar_matriz(matriz2, 2)

    mostrar_matriz(matriz1, "Matriz 1")
    mostrar_matriz(matriz2, "Matriz 2")

    sumar_matriz(matriz1, matriz2, resultado)
    mostrar_matriz(resultado, "El resultado de la suma es:")

    restar_matriz(matriz1, matriz2, resultado)
    mostrar_matriz(resultado, "El resultado de la resta es:")

    producto_matriz(matriz1, matriz2, resultado)
    mostrar_matriz(resultado, "El resultado de la multiplicación es:")

# Ejecutar el programa
if __name__ == "__main__":
    main()