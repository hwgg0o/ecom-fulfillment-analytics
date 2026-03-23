# src/analysis.py
# Fase 3: Analisis Estadistico del dataset de pedidos.
# Calcula estadisticas descriptivas de tiempos de entrega
# y correlacion entre costo de envio y satisfaccion del cliente.

import pandas as pd
import os

INPUT_PATH = os.path.join('data', 'pedidos_transformados.csv')


def cargar_datos(path):
    """Carga el dataset transformado desde la Fase 2."""
    df = pd.read_csv(path, encoding='utf-8-sig')
    print(f"  Dataset cargado: {len(df)} registros")
    return df


def estadisticas_descriptivas(df):
    """
    Calcula estadisticas descriptivas de la columna tiempo_entrega:
    - Media: promedio de dias de entrega
    - Mediana: valor central (robusta ante outliers)
    - Cuartiles Q1, Q2, Q3: distribucion del tiempo
    - Minimo y maximo: rango completo
    """
    col = df['tiempo_entrega']

    media   = col.mean()
    mediana = col.median()
    q1      = col.quantile(0.25)
    q2      = col.quantile(0.50)
    q3      = col.quantile(0.75)
    minimo  = col.min()
    maximo  = col.max()
    std     = col.std()

    print("  Estadisticas de Tiempo de Entrega (dias):")
    print(f"    Media          : {media:.2f} dias")
    print(f"    Mediana        : {mediana:.2f} dias")
    print(f"    Desv. estandar : {std:.2f} dias")
    print(f"    Minimo         : {minimo} dias")
    print(f"    Q1 (25%)       : {q1:.2f} dias")
    print(f"    Q2 (50%)       : {q2:.2f} dias")
    print(f"    Q3 (75%)       : {q3:.2f} dias")
    print(f"    Maximo         : {maximo} dias")

    return {
        'media': media, 'mediana': mediana,
        'q1': q1, 'q2': q2, 'q3': q3,
        'minimo': minimo, 'maximo': maximo, 'std': std
    }


def analisis_correlacion(df):
    """
    Calcula la correlacion de Pearson entre:
    - costo_envio: costo del envio del pedido
    - calificacion_cliente: satisfaccion del cliente (1-5)
    Interpreta el coeficiente para determinar si existe
    una relacion estadistica entre ambas variables.
    """
    correlacion = df['costo_envio'].corr(df['calificacion_cliente'])

    # Interpretacion del coeficiente de correlacion
    abs_corr = abs(correlacion)
    if abs_corr >= 0.7:
        fuerza = "fuerte"
    elif abs_corr >= 0.4:
        fuerza = "moderada"
    elif abs_corr >= 0.2:
        fuerza = "debil"
    else:
        fuerza = "muy debil o nula"

    direccion = "positiva" if correlacion > 0 else "negativa"

    print("  Correlacion: Costo de Envio vs Calificacion del Cliente")
    print(f"    Coeficiente de Pearson : {correlacion:.4f}")
    print(f"    Fuerza                 : {fuerza}")
    print(f"    Direccion              : {direccion}")
    print(f"    Interpretacion         : A mayor costo de envio, "
          f"la calificacion tiende a ser "
          f"{'mayor' if correlacion > 0 else 'menor'} "
          f"(relacion {fuerza})")

    return correlacion


def analizar():
    """
    Funcion principal de la Fase 3.
    Orquesta el analisis descriptivo y de correlacion.
    """
    print("\n[FASE 3] Analisis Estadistico")

    df = cargar_datos(INPUT_PATH)

    # Estadisticas descriptivas de tiempo de entrega
    stats = estadisticas_descriptivas(df)

    print()

    # Correlacion entre costo de envio y satisfaccion
    correlacion = analisis_correlacion(df)

    print("\n[FASE 3] Completada exitosamente.\n")
    return df, stats, correlacion


if __name__ == "__main__":
    analizar()
