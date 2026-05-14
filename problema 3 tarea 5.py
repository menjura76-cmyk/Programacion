# Juan Camilo Menjura Contreras
# Grupo: 213022_702
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
# #Fase 5 Problema 3
# Auditoria de inventario
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Módulo para determinar la cantidad exacta a pedir.
    Lógica: Si el actual < mínimo, devuelve la diferencia.
    De lo contrario, devuelve 0. [cite: 40, 42, 43]
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

def ejecutar_auditoria():
    # Matriz: [Código, Nombre, Stock Actual, Stock Mínimo] [cite: 37, 39]
    inventario = [
        ["H001", "RTX 4060 Ti", 2, 5],
        ["H002", "Ryzen 7 7700X", 8, 4],
        ["H003", "Teclado Mecánico", 1, 6],
        ["H004", "SSD 1TB NVMe", 12, 12],
        ["H005", "Fuente 750W Gold", 3, 7]
    ]

    print("--- INFORME DE PEDIDOS REQUERIDOS ---")
    
    # Recorremos la matriz para procesar cada artículo [cite: 87, 102]
    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        actual = articulo[2]
        minimo = articulo[3]

        # Llamado al módulo de cálculo [cite: 40, 61]
        cantidad_pedir = calcular_cantidad_a_pedir(actual, minimo)

        # Salida: Nombre y cantidad exacta [cite: 44]
        print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad_pedir}")

if __name__ == "__main__":
    ejecutar_auditoria()
    