# Nombre del estudiante: Jhon Andrey Castellanos Silva
# Grupo: 213022A_2204
# Programa: Ingeniería de Sistemas

# Informacion de inventario
# Cada fila contiene: codigo, nombre, stock actual y stock minimo requerido.
inventario = [
    [101, "Teclado", 15, 10],
    [102, "Mouse", 4, 10],
    [103, "Monitor", 3, 10],
    [104, "Impresora", 10, 5],
    [105, "Audifonos", 6, 10]
]
# Funcion para la cantidad de unidades que se deben solicitar.
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Presentacion del reporte.
print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
print("------------------------------------------")

# Recorrido de la matriz y calculo de las cantidades a solicitar.

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_reabastecimiento(stock_actual, stock_minimo)

    print(f"Articulo: {nombre} | Cantidad a solicitar: {cantidad_pedir}")

# Resumen de articulos que requieren reabastecimiento.
articulos_por_reabastecer = 0
total_unidades = 0

for articulo in inventario:
    cantidad_pedir = calcular_reabastecimiento(articulo[2], articulo[3])

    if cantidad_pedir > 0:
        articulos_por_reabastecer += 1
        total_unidades += cantidad_pedir

print("------------------------------------------")
print(f"Articulos que requieren reabastecimiento: {articulos_por_reabastecer}")
print(f"Total de unidades por solicitar: {total_unidades}")
