#Santiago Vasquez Avila
#Problema 3-Fase 5
#Grupo: 213022_869
#Tutor: Neider Duan Barbosa Castro
stock_minimo = 20
inventario = [
    [1134, "Balon", 0, stock_minimo],
    [2436, "Patines", 0, stock_minimo],
    [8745, "Aro", 0, stock_minimo],
    [5739, "Frisby", 0, stock_minimo],
    [3634, "Tejo", 0, stock_minimo]]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


for fila in inventario:
    codigo = fila[0]
    nombre = fila[1]
    while True:
        try:
            stock_actual = int(input("Ingresa el stock actual de " + nombre + " (codigo " + str(codigo) + "): "))
        except ValueError:
            print("No se pueden ingresar letras.")
            continue
        if stock_actual < 0:
            print("El stock no puede ser negativo.")
            continue
        break
    fila[2] = stock_actual

print("\nCantidad a pedir:")
for fila in inventario:
    nombre = fila[1]
    stock_actual = fila[2]
    minimo = fila[3]
    cantidad_pedir = calcular_cantidad_pedir(stock_actual, minimo)
    print(nombre + ": " + str(cantidad_pedir))