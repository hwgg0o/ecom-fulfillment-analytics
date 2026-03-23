# src/visualize.py
# Fase 4: Visualizacion de datos del analisis logistico.
# Genera tres graficas guardadas en output/:
# - Histograma de tiempos de entrega (Matplotlib)
# - Boxplot de costos de envio por region (Seaborn)
# - Scatter plot: tiempo de entrega vs calificacion (Matplotlib)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

INPUT_PATH    = os.path.join('data', 'pedidos_transformados.csv')
OUTPUT_FOLDER = 'output'


def cargar_datos(path):
    """Carga el dataset transformado desde la Fase 2."""
    df = pd.read_csv(path, encoding='utf-8-sig')
    print(f"  Dataset cargado: {len(df)} registros")
    return df


def histograma_tiempos_entrega(df):
    """
    Histograma de frecuencia de tiempos de entrega.
    Permite detectar cuellos de botella logisticos
    identificando los rangos de dias mas frecuentes.
    Guardado en output/histograma_tiempos.png
    """
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.hist(
        df['tiempo_entrega'],
        bins=14,
        color='steelblue',
        edgecolor='white',
        linewidth=0.8
    )

    # Lineas de referencia para media y mediana
    media   = df['tiempo_entrega'].mean()
    mediana = df['tiempo_entrega'].median()
    ax.axvline(media,   color='red',    linestyle='--',
               linewidth=1.5, label=f'Media: {media:.1f} dias')
    ax.axvline(mediana, color='orange', linestyle='-.',
               linewidth=1.5, label=f'Mediana: {mediana:.0f} dias')

    ax.set_title('Distribucion de Tiempos de Entrega',
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Tiempo de Entrega (dias)', fontsize=12)
    ax.set_ylabel('Frecuencia (pedidos)', fontsize=12)
    ax.legend(fontsize=11)
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    path = os.path.join(OUTPUT_FOLDER, 'histograma_tiempos.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"  Histograma guardado en: {path}")


def boxplot_costos_region(df):
    """
    Boxplot de costos de envio por region geografica.
    Compara la variabilidad entre regiones e identifica
    valores atipicos (outliers) por zona.
    Guardado en output/boxplot_costos_region.png
    """
    fig, ax = plt.subplots(figsize=(10, 6))

    # Paleta de colores por region
    paleta = {
        'Norte': '#4C72B0',
        'Sur':   '#DD8452',
        'Este':  '#55A868',
        'Oeste': '#C44E52'
    }

    sns.boxplot(
        data=df,
        x='region',
        y='costo_envio',
        hue='region',
        palette=paleta,
        order=['Norte', 'Sur', 'Este', 'Oeste'],
        width=0.5,
        flierprops=dict(marker='o', markersize=4, alpha=0.5),
        legend=False,
        ax=ax
    )

    ax.set_title('Variabilidad de Costo de Envio por Region',
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Region Geografica', fontsize=12)
    ax.set_ylabel('Costo de Envio ($)', fontsize=12)
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    path = os.path.join(OUTPUT_FOLDER, 'boxplot_costos_region.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"  Boxplot guardado en: {path}")


def scatter_entrega_calificacion(df):
    """
    Scatter plot de tiempo de entrega vs calificacion del cliente.
    Permite visualizar si entregas mas tardias generan
    menor satisfaccion del cliente.
    Guardado en output/scatter_entrega_calificacion.png
    """
    fig, ax = plt.subplots(figsize=(10, 6))

    # Color por region para agregar dimension adicional
    regiones = df['region'].unique()
    colores  = ['#4C72B0', '#DD8452', '#55A868', '#C44E52']
    color_map = dict(zip(regiones, colores))

    for region, grupo in df.groupby('region'):
        ax.scatter(
            grupo['tiempo_entrega'],
            grupo['calificacion_cliente'],
            label=region,
            color=color_map[region],
            alpha=0.5,
            s=25
        )

    # Linea de tendencia general
    ax.plot(
        sorted(df['tiempo_entrega'].unique()),
        [df[df['tiempo_entrega'] == t]['calificacion_cliente'].mean()
         for t in sorted(df['tiempo_entrega'].unique())],
        color='black', linewidth=2, linestyle='--',
        label='Tendencia promedio'
    )

    ax.set_title('Tiempo de Entrega vs Calificacion del Cliente',
                 fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Tiempo de Entrega (dias)', fontsize=12)
    ax.set_ylabel('Calificacion del Cliente (1-5)', fontsize=12)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.legend(fontsize=10, title='Region')
    ax.grid(alpha=0.3)

    plt.tight_layout()
    path = os.path.join(OUTPUT_FOLDER, 'scatter_entrega_calificacion.png')
    plt.savefig(path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"  Scatter plot guardado en: {path}")


def visualizar():
    """
    Funcion principal de la Fase 4.
    Orquesta la generacion de las tres graficas.
    """
    print("\n[FASE 4] Visualizacion de Datos")

    # Crear carpeta output si no existe
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    df = cargar_datos(INPUT_PATH)

    histograma_tiempos_entrega(df)
    boxplot_costos_region(df)
    scatter_entrega_calificacion(df)

    print("[FASE 4] Completada exitosamente.\n")
    return df


if __name__ == "__main__":
    visualizar()
