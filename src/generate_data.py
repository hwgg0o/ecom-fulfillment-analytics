# src/generate_data.py
# Fase 1: Generacion del dataset simulado de 1000 pedidos.
# Genera valores con distribuciones especificas para simular
# el comportamiento real de una tienda de e-commerce.
# Replicable desde cualquier entorno con numpy y pandas.

import numpy as np
import pandas as pd
import os

# Semilla fija para reproducibilidad del dataset
# Cualquier entorno que ejecute este script obtendra el mismo resultado
SEED = 42
np.random.seed(SEED)

N = 1000  # Total de pedidos a simular

OUTPUT_FOLDER = 'data'
OUTPUT_FILE   = 'pedidos.csv'


def generar_pedidos():
    """
    Genera un DataFrame con 1000 pedidos simulados.
    Cada columna sigue una distribucion estadistica especifica
    para representar fielmente el comportamiento logistico real.
    """

    # ID de pedido: secuencia numerica unica desde 1001
    id_pedido = np.arange(1001, 1001 + N)

    # Monto de venta: distribucion uniforme entre $10 y $500
    # Representa el precio pagado por el cliente
    monto_venta = np.round(
        np.random.uniform(10, 500, N), 2
    )

    # Costo de envio: distribucion normal centrada en $15
    # La mayoria de envios cuestan cerca de $15 (desv. est. = 5)
    # Se recortan valores negativos a un minimo de $1
    costo_envio = np.round(
        np.clip(np.random.normal(15, 5, N), 1, None), 2
    )

    # Tiempo de entrega: enteros entre 1 y 14 dias
    # Ideal para histogramas de analisis logistico
    tiempo_entrega = np.random.randint(1, 15, N)

    # Calificacion del cliente: valores del 1 al 5
    # Se introducen NaN en el 5% de registros para practica de limpieza
    calificacion = np.random.choice([1, 2, 3, 4, 5], N).astype(float)
    indices_nulos = np.random.choice(N, size=int(N * 0.05), replace=False)
    calificacion[indices_nulos] = np.nan

    # Region geografica: 4 categorias aleatorias
    region = np.random.choice(['Norte', 'Sur', 'Este', 'Oeste'], N)

    # Peso del paquete: valores entre 0.5 kg y 30 kg
    # Para analisis de correlacion con costo de envio
    peso_paquete = np.round(np.random.uniform(0.5, 30, N), 2)

    # Indicador de descuento: variable booleana (30% de probabilidad)
    # Generada con distribucion binomial
    con_descuento = np.random.binomial(1, 0.3, N).astype(bool)

    # Stock restante: enteros entre 0 y 500 unidades
    # Para consultas de reabastecimiento
    stock_restante = np.random.randint(0, 501, N)

    # Minutos de procesamiento: valores decimales de alta precision
    # Para practicar redondeo y manipulacion de tipos
    minutos_procesamiento = np.round(np.random.uniform(1.0, 120.0, N), 4)

    # Construir el DataFrame con todas las columnas
    df = pd.DataFrame({
        'id_pedido':             id_pedido,
        'monto_venta':           monto_venta,
        'costo_envio':           costo_envio,
        'tiempo_entrega':        tiempo_entrega,
        'calificacion_cliente':  calificacion,
        'region':                region,
        'peso_paquete':          peso_paquete,
        'con_descuento':         con_descuento,
        'stock_restante':        stock_restante,
        'minutos_procesamiento': minutos_procesamiento,
    })

    return df


def guardar_csv(df):
    """
    Guarda el dataset generado en data/pedidos.csv.
    Crea la carpeta data/ si no existe.
    """
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    path = os.path.join(OUTPUT_FOLDER, OUTPUT_FILE)
    df.to_csv(path, index=False, encoding='utf-8-sig')
    print(f"  Dataset guardado en: {path}")


def main():
    print("\n[FASE 1] Generacion del dataset de pedidos")
    print(f"  Semilla: {SEED} | Pedidos: {N}")

    df = generar_pedidos()

    # Resumen rapido del dataset generado
    print(f"  Columnas     : {list(df.columns)}")
    print(f"  Registros    : {len(df)}")
    print(f"  Nulos totales: {df.isnull().sum().sum()} "
          f"(calificacion_cliente)")
    print(f"  Con descuento: {df['con_descuento'].sum()} pedidos")
    print(f"  Regiones     : {df['region'].value_counts().to_dict()}")

    guardar_csv(df)
    print("[FASE 1] Completada exitosamente.\n")
    return df


if __name__ == "__main__":
    main()
