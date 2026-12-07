"""Problema 3: cálculo de cantidades para reabastecer un inventario."""


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve las unidades necesarias para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def main():
    # Columnas: código, nombre, stock actual y stock mínimo requerido.
    inventario = [
        ["A001", "Cuaderno", 8, 15],
        ["A002", "Lápiz", 20, 20],
        ["A003", "Borrador", 18, 10],
        ["A004", "Marcador", 0, 12],
        ["A005", "Carpeta", 14, 15],
    ]

    print("Cantidad a solicitar por artículo (unidades)")
    for _, nombre, stock_actual, stock_minimo in inventario:
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre}: {cantidad}")


if __name__ == "__main__":
    main()
