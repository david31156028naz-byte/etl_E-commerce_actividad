ventas_crudas = [
    "1001 | Laptop Pro 15 | Electronica | 1250.00 | 1 ",
    "1002|mouse inalambrico|ELECTRONICA|-25.50|2",
    "1003|Teclado Mecanico|accesorios|85.00|0",
    "1004|Monitor 27 pulgadas|Electronica|None|1",
    "1005|Silla Ergonomica|Muebles|310.00|2",
    "1006| mouse INALAMBRICO |electronica|25.50|3",
    "1007|Webcam HD|Accesorios|45.00|-1",
    "1008|Escritorio Elevable|MUEBLES|450.00|1",
    "1009|Hub USB-C|Accesorios||4",
    "1010|Laptop Pro 15|Electronica|1250.00|2",
    "1011|auriculares bluetooth|ACCESORIOS|60.00|2",
    "1012|Silla Ergonomica|muebles|310.00|1",
]


def limpiar_y_validar_ventas(registros_crudos):
    # Limpia texto, valida calidad y devuelve (ventas_validas, descartados).
    ventas_validas = []
    descartados = 0

    for fila in registros_crudos:
        partes = [campo.strip() for campo in fila.split("|")]
        id_venta = partes[0]
        producto = partes[1].title()
        categoria = partes[2].title()
        precio_texto = partes[3]
        cantidad_texto = partes[4]

        if (
            precio_texto == ""
            or precio_texto.lower() == "none"
            or cantidad_texto == ""
            or cantidad_texto.lower() == "none"
        ):
            descartados += 1
            continue

        try:
            precio = float(precio_texto)
            cantidad = int(cantidad_texto)
        except ValueError:
            descartados += 1
            continue

        if precio <= 0 or cantidad <= 0:
            descartados += 1
            continue

        subtotal = precio * cantidad
        ventas_validas.append({
            "id_venta": id_venta,
            "producto": producto,
            "categoria": categoria,
            "precio": precio,
            "cantidad": cantidad,
            "subtotal": subtotal,
        })

    return ventas_validas, descartados


def calcular_metricas(ventas_validas):
    # Calcula ingreso total, ticket promedio y producto con mayor ingreso.
    ingreso_total = 0.0
    ingresos_por_producto = {}

    for venta in ventas_validas:
        ingreso_total += venta["subtotal"]
        prod = venta["producto"]
        if prod not in ingresos_por_producto:
            ingresos_por_producto[prod] = 0.0
        ingresos_por_producto[prod] += venta["subtotal"]

    if len(ventas_validas) > 0:
        ticket_promedio = ingreso_total / len(ventas_validas)
    else:
        ticket_promedio = 0.0

    producto_top = None
    mayor_ingreso = 0.0

    for prod, total_prod in ingresos_por_producto.items():
        if total_prod > mayor_ingreso:
            mayor_ingreso = total_prod
            producto_top = prod

    return {
        "ingreso_total": ingreso_total,
        "ticket_promedio": ticket_promedio,
        "producto_top": producto_top,
        "mayor_ingreso": mayor_ingreso,
    }


def mostrar_reporte(metricas, descartados, total_validas):
    # Imprime en consola el reporte final de ventas.
    print("=== REPORTE DE VENTAS E-COMMERCE ===")
    print(f"Ventas válidas procesadas: {total_validas}")
    print(f"Registros descartados: {descartados}")
    print(f"Ingreso total: {metricas['ingreso_total']:.2f}")
    print(f"Ticket promedio por venta válida:"
          f"{metricas['ticket_promedio']:.2f}")
    if metricas["producto_top"] is not None:
        print(
            f"Producto con mayor ingreso: {metricas['producto_top']} "
            f"({metricas['mayor_ingreso']:.2f})"
        )


if __name__ == "__main__":
    validas, total_descartados = limpiar_y_validar_ventas(ventas_crudas)
    resumen = calcular_metricas(validas)
    mostrar_reporte(resumen, total_descartados, len(validas))
