# Mini-Pipeline ETL de Ventas E-commerce

## Problema de negocio
Los registros de ventas del e-commerce llegan con errores de captura (espacios extra, distintas mayúsculas/minúsculas, valores None o vacíos, precios negativos y cantidades en cero o negativas). Sin limpiar ni validar, los reportes de ingresos serían incorrectos.

## Qué hace el pipeline (Python puro)
1. *Limpieza y normalización (limpiar_y_validar_ventas)*: separa campos por |, aplica .strip() y .title(), y descarta registros inválidos llevando el conteo de descartados.
2. *Cálculo de KPIs (calcular_metricas)*: calcula subtotal = precio * cantidad, ingreso total, ticket promedio por venta válida y producto con mayor ingreso.
3. *Reporte (mostrar_reporte)*: muestra el resumen de métricas en consola.

## Ejecución
```bash
python src/pipeline_etl.py

**Resultados obtenidos con el dataset de prueba**

Ventas válidas procesadas: 7

Registros descartados: 5

Ingreso total: 5326.50

Ticket promedio por venta válida: 760.93

Producto con mayor ingreso: Laptop Pro 15 (3750.00)