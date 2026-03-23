# E-Commerce Fulfillment Analytics

A Python data analytics pipeline that simulates and analyzes the
logistic performance of 1,000 e-commerce orders across 5 structured
phases: data generation, transformation, statistical analysis,
visualization, and export.

## Pipeline Phases

```
generate_data.py → transform.py → analysis.py → visualize.py → export.py
      ↓                ↓               ↓               ↓             ↓
 data/pedidos     data/pedidos    Console stats    output/*.png  output/*.csv
    .csv          _transform.csv                               output/*.xlsx
```

| Phase | Script | Description |
|-------|--------|-------------|
| 1 | `src/generate_data.py` | Generates 1,000 simulated orders with NumPy distributions |
| 2 | `src/transform.py` | Queries, null cleaning and regional grouping |
| 3 | `src/analysis.py` | Descriptive statistics and Pearson correlation |
| 4 | `src/visualize.py` | Histogram, boxplot and scatter plot |
| 5 | `src/export.py` | Exports critical orders CSV and regional Excel report |

## Project Structure

```
ecom-fulfillment-analytics/
├── src/
│   ├── generate_data.py   # Phase 1 - Dataset generation (seed=42)
│   ├── transform.py       # Phase 2 - Cleaning and transformation
│   ├── analysis.py        # Phase 3 - Statistical analysis
│   ├── visualize.py       # Phase 4 - Charts and plots
│   └── export.py          # Phase 5 - CSV and Excel export
├── data/                  # Auto-generated (not tracked by git)
├── output/                # Auto-generated (not tracked by git)
├── Main.py                # Pipeline orchestrator
└── requirements.txt
```

## Output Files

| File | Description |
|------|-------------|
| `data/pedidos.csv` | Raw simulated dataset (1,000 orders) |
| `data/pedidos_transformados.csv` | Cleaned dataset |
| `output/histograma_tiempos.png` | Delivery time frequency histogram |
| `output/boxplot_costos_region.png` | Shipping cost variability by region |
| `output/scatter_entrega_calificacion.png` | Delivery time vs customer rating |
| `output/pedidos_criticos.csv` | Orders with delivery > 10 days or cost > $20 |
| `output/resumen_estadistico.xlsx` | Regional stats report (3 sheets) |

## Simulated Dataset Schema

| Column | Distribution | Description |
|--------|-------------|-------------|
| id_pedido | `np.arange` | Unique order ID |
| monto_venta | `uniform(10, 500)` | Sale amount ($) |
| costo_envio | `normal(15, 5)` | Shipping cost ($) |
| tiempo_entrega | `randint(1, 15)` | Delivery time (days) |
| calificacion_cliente | `choice(1-5)` | Customer rating (5% NaN) |
| region | `choice` | Norte / Sur / Este / Oeste |
| peso_paquete | `uniform(0.5, 30)` | Package weight (kg) |
| con_descuento | `binomial(1, 0.3)` | Discount applied (bool) |
| stock_restante | `randint(0, 500)` | Remaining inventory |
| minutos_procesamiento | `uniform(1, 120)` | Processing time (min) |

## Requirements

```bash
pip install -r requirements.txt
```

## Usage

**Run the full pipeline:**
```bash
python Main.py
```

**Run individual phases:**
```bash
python src/generate_data.py   # Phase 1 only
python src/transform.py       # Phase 2 only
python src/analysis.py        # Phase 3 only
python src/visualize.py       # Phase 4 only
python src/export.py          # Phase 5 only
```

> **Note:** The dataset is reproducible. The fixed seed `42` in
> `generate_data.py` guarantees identical results across all environments.

## Tech Stack

- Python 3.13
- NumPy 2.4
- Pandas 3.0
- Matplotlib 3.10
- Seaborn 0.13
- OpenPyXL 3.1
