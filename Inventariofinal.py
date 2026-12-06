# Matriz de inventario:
# [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Cuaderno", 12, 20],
    ["A002", "Lapicero", 50, 30],
    ["A003", "Resaltador", 5, 15],
    ["A004", "Borrador", 25, 25],
    ["A005", "Carpeta", 3, 10],
    ["A006", "Regla", 18, 10],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_informe(matriz):
    """Muestra el nombre de cada artículo y la cantidad a pedir."""
    print("=" * 45)
    print("   INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 45)
    print(f"{'Artículo':<20}{'Cantidad a pedir':>20}")
    print("-" * 45)
    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{cantidad:>20}")
    print("=" * 45)


def main():
    mostrar_informe(inventario)


if __name__ == "__main__":
    main()