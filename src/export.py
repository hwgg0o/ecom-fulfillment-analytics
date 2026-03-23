# src/export.py
# Fase 5: Exportacion de resultados finales.
# Genera dos archivos de salida:
# - CSV: pedidos criticos para seguimiento operativo
# - Excel: resumen estadistico por region con multiples hojas

import pandas as pd
import os

INPUT_PATH    = os.path.join('data', 'pedidos_transformados.csv')
OUTPUT_FOLDER = 'output'


def cargar_datos(path):
    """Carga el dataset transformado desde la Fase 2."""
    df = pd.read_csv(path, encoding='utf-8-sig')
    print(f"  Dataset cargado: {len(df)} registros")
    return df


def exportar_pedidos_criticos(df):
    """
    Filtra y exporta los pedidos criticos a CSV.
    Criterio: tiempo de entrega mayor a 10 dias
    o costo de envio superior a $20.
    Archivo: output/pedidos_criticos.csv
    """
    criticos = df.query('tiempo_entrega > 10 or costo_envio > 20')

    path = os.path.join(OUTPUT_FOLDER, 'pedidos_criticos.csv')
    criticos.to_csv(path, index=False, encoding='utf-8-sig')

    print(f"  Pedidos criticos exportados: {len(criticos)} registros")
    print(f"  Archivo: {path}")
    return criticos


def calcular_resumen_region(df):
    """
    Calcula el resumen estadistico completo por region:
    - Total de pedidos y ventas
    - Costo de envio promedio, minimo y maximo
    - Tiempo de entrega promedio
    - Calificacion promedio del cliente
    - Porcentaje de pedidos con descuento
    """
    resumen = df.groupby('region').agg(
        total_pedidos=('id_pedido', 'count'),
        ventas_totales=('monto_venta', 'sum'),
        venta_promedio=('monto_venta', 'mean'),
        costo_envio_promedio=('costo_envio', 'mean'),
        costo_envio_min=('costo_envio', 'min'),
        costo_envio_max=('costo_envio', 'max'),
        entrega_promedio_dias=('tiempo_entrega', 'mean'),
        calificacion_promedio=('calificacion_cliente', 'mean'),
        pedidos_con_descuento=('con_descuento', 'sum')
    ).round(2).reset_index()

    # Porcentaje de pedidos con descuento por region
    resumen['pct_con_descuento'] = (
        resumen['pedidos_con_descuento'] /
        resumen['total_pedidos'] * 100
    ).round(1)

    return resumen


def calcular_estadisticas_generales(df):
    """
    Genera un resumen de estadisticas generales del dataset:
    media, mediana, desviacion estandar y cuartiles
    para las columnas numericas principales.
    """
    cols = [
        'monto_venta', 'costo_envio',
        'tiempo_entrega', 'calificacion_cliente',
        'peso_paquete', 'minutos_procesamiento'
    ]
    stats = df[cols].describe().round(2)
    return stats


def exportar_excel(df):
    """
    Exporta el resumen estadistico a Excel con tres hojas:
    - Hoja 1: Resumen por Region
    - Hoja 2: Estadisticas Generales
    - Hoja 3: Pedidos con Descuento
    Archivo: output/resumen_estadistico.xlsx
    """
    path = os.path.join(OUTPUT_FOLDER, 'resumen_estadistico.xlsx')

    resumen_region  = calcular_resumen_region(df)
    stats_generales = calcular_estadisticas_generales(df)
    con_descuento   = df[df['con_descuento'] == True].copy()

    with pd.ExcelWriter(path, engine='openpyxl') as writer:
        # Hoja 1: Resumen por region
        resumen_region.to_excel(
            writer,
            sheet_name='Resumen por Region',
            index=False
        )
        # Hoja 2: Estadisticas generales
        stats_generales.to_excel(
            writer,
            sheet_name='Estadisticas Generales'
        )
        # Hoja 3: Pedidos con descuento
        con_descuento.to_excel(
            writer,
            sheet_name='Pedidos con Descuento',
            index=False
        )

    print(f"  Excel exportado con 3 hojas:")
    print(f"    - Resumen por Region     ({len(resumen_region)} filas)")
    print(f"    - Estadisticas Generales (describe completo)")
    print(f"    - Pedidos con Descuento  ({len(con_descuento)} filas)")
    print(f"  Archivo: {path}")


def exportar():
    """
    Funcion principal de la Fase 5.
    Orquesta la exportacion a CSV y Excel.
    """
    print("\n[FASE 5] Exportacion de Resultados")

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    df = cargar_datos(INPUT_PATH)

    # Exportar pedidos criticos a CSV
    exportar_pedidos_criticos(df)

    print()

    # Exportar resumen estadistico a Excel
    exportar_excel(df)

    print("\n[FASE 5] Completada exitosamente.\n")


if __name__ == "__main__":
    exportar()
