# Fase 5 - Evaluación Final POA
# Problema 3
# Autor: Daniel Nicolás Herrera Roldan
# Curso: Fundamentos de Programación

# Función para calcular la cantidad de artículos que se deben pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Matriz del inventario
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    ["A001", "Harina", 10, 20],
    ["A002", "Azúcar", 30, 20],
    ["A003", "Huevos", 15, 18],
    ["A004", "Leche", 25, 25],
    ["A005", "Chocolate", 8, 15]
]

print("      REPORTE DE REABASTECIMIENTO")

# Recorrer la matriz

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo)

    print("----------------------------------------------")
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", pedido)

print("----------------------------------------------")
print("Fin del reporte.")