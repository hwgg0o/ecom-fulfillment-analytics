# src/transform.py
# Fase 2: Estructuracion y Manipulacion del dataset.
# Aplica consultas, limpieza de nulos y agrupamiento
# sobre el dataset generado en la Fase 1.

import pandas as pd
import os

INPUT_PATH  = os.path.join('data', 'pedidos.csv')
OUTPUT_PATH = os.path.join('data', 'pedidos_transformados.csv')


def cargar_datos(path):
    """Carga el dataset desde data/pedidos.csv."""
    df = pd.read_csv(path, encoding='utf-8-sig')
    print(f"  Dataset cargado: {len(df)} registros | "
          f"{df.shape[1]} columnas")
    return df


def consultar_pedidos_criticos(df):
    """
    Aplica filtro con .query() para extraer pedidos criticos:
    - Tiempo de entrega mayor a 10 dias, O
    - Costo de envio superior a $20
    Retorna el subconjunto filtrado.
    """
    criticos = df.query(
        'tiempo_entrega > 10 or costo_envio > 20'
    )
    print(f"  Pedidos criticos encontrados: {len(criticos)} "
          f"({len(criticos)/len(df)*100:.1f}% del total)")
    return criticos


def limpiar_nulos(df):
    """
    Identifica y rellena valores nulos en calificacion_cliente
    usando la mediana de la columna.
    La mediana es mas robusta que la media ante valores extremos.
    """
    nulos_antes = df['calificacion_cliente'].isnull().sum()
    mediana = df['calificacion_cliente'].median()
    df['calificacion_cliente'] = df['calificacion_cliente'].fillna(
        mediana
    )
    nulos_despues = df['calificacion_cliente'].isnull().sum()
    print(f"  Nulos en calificacion_cliente: "
          f"{nulos_antes} → {nulos_despues} "
          f"(imputados con mediana: {mediana})")
    return df


def agrupar_por_region(df):
    """
    Calcula el costo promedio de envio por region geografica
    usando .groupby().
    Retorna DataFrame con el resumen por region.
    """
    resumen = df.groupby('region').agg(
        costo_envio_promedio=('costo_envio', 'mean'),
        total_pedidos=('id_pedido', 'count'),
        monto_total_ventas=('monto_venta', 'sum')
    ).round(2).reset_index()

    print(f"  Resumen por region:")
    for _, row in resumen.iterrows():
        print(f"    {row['region']:6s} → "
              f"envio promedio: ${row['costo_envio_promedio']:.2f} | "
              f"pedidos: {row['total_pedidos']} | "
              f"ventas: ${row['monto_total_ventas']:,.2f}")
    return resumen


def guardar_transformado(df):
    """Guarda el dataset limpio en data/pedidos_transformados.csv."""
    df.to_csv(OUTPUT_PATH, index=False, encoding='utf-8-sig')
    print(f"  Dataset transformado guardado en: {OUTPUT_PATH}")


def transformar():
    """
    Funcion principal de la Fase 2.
    Orquesta carga, consulta, limpieza y agrupamiento.
    Retorna df transformado y resumen por region.
    """
    print("\n[FASE 2] Estructuracion y Manipulacion")

    df = cargar_datos(INPUT_PATH)

    # Consulta de pedidos criticos
    criticos = consultar_pedidos_criticos(df)

    # Limpieza de nulos en calificacion
    df = limpiar_nulos(df)

    # Agrupamiento por region
    resumen_region = agrupar_por_region(df)

    # Guardar dataset limpio
    guardar_transformado(df)

    print("[FASE 2] Completada exitosamente.\n")
    return df, criticos, resumen_region


if __name__ == "__main__":
    transformar()
