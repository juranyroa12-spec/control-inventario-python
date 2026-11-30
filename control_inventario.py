
# Problema 3: Control de inventario
# Fundamentos de Programacion - Fase 5

# Matriz con cinco articulos
inventario = [
    ["A001", "Arroz", 10, 20],
    ["A002", "Aceite", 15, 10],
    ["A003", "Azucar", 5, 15],
    ["A004", "Leche", 8, 12],
    ["A005", "Cafe", 25, 20]
]

# Funcion para calcular la cantidad a pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Recorrer la matriz y mostrar los resultados
total_reabastecimiento = 0

print("====================================")
print("       CONTROL DE INVENTARIO")
print("====================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("\nArticulo:", nombre)
    print("Cantidad que debe solicitar:", cantidad_pedir)

    total_reabastecimiento += cantidad_pedir

print("\n====================================")
print("TOTAL DE UNIDADES A SOLICITAR:", total_reabastecimiento)
print("====================================")
