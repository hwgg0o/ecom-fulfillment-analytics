# Main.py
# Orquestador principal del analisis de desempeno logistico.
# Ejecuta las 5 fases en secuencia:
#   Fase 1: Generacion del dataset simulado
#   Fase 2: Estructuracion y manipulacion
#   Fase 3: Analisis estadistico
#   Fase 4: Visualizacion de datos
#   Fase 5: Exportacion de resultados
#
# Uso:
#   python Main.py

from src.generate_data import main as fase1
from src.transform     import transformar as fase2
from src.analysis      import analizar as fase3
from src.visualize     import visualizar as fase4
from src.export        import exportar as fase5


def main():
    print("=" * 55)
    print("  ANALISIS DE DESEMPENO LOGISTICO - ECOM")
    print("=" * 55)

    # Fase 1: Generar dataset de 1000 pedidos simulados
    fase1()

    # Fase 2: Consultas, limpieza y agrupamiento
    fase2()

    # Fase 3: Estadisticas descriptivas y correlacion
    fase3()

    # Fase 4: Histograma, boxplot y scatter plot
    fase4()

    # Fase 5: Exportar CSV de criticos y Excel por region
    fase5()

    print("=" * 55)
    print("  ANALISIS COMPLETADO EXITOSAMENTE")
    print("  Archivos generados en output/:")
    print("    - histograma_tiempos.png")
    print("    - boxplot_costos_region.png")
    print("    - scatter_entrega_calificacion.png")
    print("    - pedidos_criticos.csv")
    print("    - resumen_estadistico.xlsx")
    print("=" * 55)


if __name__ == "__main__":
    main()
