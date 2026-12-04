def cantidad(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


inventario = [
    ["01", "Teclado", 4, 10],
    ["02", "Mouse", 12, 10],
    ["03", "Monitor", 2, 5],
    ["04", "Cable usb", 8, 8],
    ["05", "Audifonos", 1, 6],
]

for fila in inventario:
    nombre = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]
    pedir = cantidad(stock_actual, stock_minimo)
    print(f"{nombre}: {pedir}")