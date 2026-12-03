# Modelos de Demanda Transaccionales y la Pandemia

<img src="docs/flags/gb.svg" width="20" alt="English"> [English](README.md) · <img src="docs/flags/py.svg" width="20" alt="Español"> **Español**

Código del paper **"Construcción de modelos predictivos en el sector ferretero a partir de datos
transaccionales: efectos de la pandemia"**, presentado como exposición destacada en CACIC 2025.

¿El shock del COVID-19 arruina los modelos de demanda construidos con el historial de ventas de un
distribuidor? Con 12 años de transacciones de un distribuidor ferretero mayorista, ajustamos modelos
simples por SKU (lineal, cuadrático, KNN) sobre varias versiones de los datos, con y sin los meses de
pandemia y con y sin filtrado de atípicos, y comparamos cuántos productos describe bien cada versión.

![Sin los meses de pandemia aumenta la cantidad de SKUs con R² ≥ 0,6](docs/figures/key_result.png)

## Resultados principales

SKUs (últimos 48 meses de historia, unidades mensuales) cuyo modelo ganador alcanza un R² ≥ 0,6
dentro de la muestra:

| Dataset | Meses de pandemia | Filtro de atípicos | SKUs modelados | R² ≥ 0,6 | KNN / Cuadrático / Lineal |
|---|---|---|---:|---:|---|
| `N_48_P` | incluidos | ninguno | 2.660 | 308 | 298 / 9 / 1 |
| `N_48_NP` | excluidos | ninguno | 2.583 | 338 | 248 / 83 / 7 |
| `F_48_P` | incluidos | IQR | 2.660 | 303 | 270 / 9 / 24 |
| `F_48_NP` | excluidos | IQR | 2.568 | **361** | 240 / 92 / 29 |

- Sacar los meses de pandemia aumenta los SKUs bien ajustados un 10 % con datos naturales
  (308 → 338) y un 19 % con filtro IQR (303 → 361).
- Con la pandemia incluida, KNN gana casi todos los SKUs bien ajustados. Sin esos meses, el modelo
  cuadrático gana muchas más veces (9 → 83 con datos naturales, 9 → 92 con filtro).
- Como máximo el 14 % de los SKUs llega a R² ≥ 0,6 en alguna versión: a nivel mensual, la mayor parte
  del surtido es ruidosa.

Estos números salen de la corrida de [`Sales_Forecasting.ipynb`](Sales_Forecasting.ipynb) con los
datos reales usados en el paper y están en
[`results/model_winners_by_dataset.csv`](results/model_winners_by_dataset.csv).

## Método

Un notebook, [`Sales_Forecasting.ipynb`](Sales_Forecasting.ipynb):

1. **Carga y limpieza.** Une cabecera de ventas, detalle de ventas y maestro de productos; unifica
   códigos de producto que cambiaron con el tiempo; agrega unidades por SKU y mes (enero 2011 –
   diciembre 2022).
2. **Datasets.** Natural (`N`) o filtrado por IQR (`F`) × toda la historia (`T`) o SKUs vendidos en
   cada uno de los últimos 4 años (`48`) × con (`P`) o sin (`NP`, hasta febrero 2020) pandemia. Cada
   SKU necesita al menos 4 observaciones mensuales.
3. **Ajuste por SKU.** Regresión lineal contra cuadrática sobre el índice de mes (gana el mejor R²
   dentro de la muestra) y luego ese ganador contra regresión KNN (k = 3). Se registran R², MAE y RMSE.
4. **Comparación.** Ganadores por dataset, con y sin el umbral R² ≥ 0,6; tendencia de los SKUs bien
   ajustados; gráficos de los mejores ajustes.

## Cómo reproducir

Requisito: [uv](https://docs.astral.sh/uv/). uv instala Python 3.12 y las versiones fijadas en
[`uv.lock`](uv.lock).

```bash
git clone https://github.com/icaceresc/transactional-demand-models.git
cd transactional-demand-models
uv sync                                         # crea .venv desde uv.lock
uv run python scripts/make_synthetic_data.py    # datos sintéticos en Dataset/
uv run jupyter nbconvert --to notebook --execute Sales_Forecasting.ipynb --output-dir outputs/executed
```

La corrida tarda alrededor de un minuto. El notebook ejecutado queda en `outputs/executed/` y los
gráficos en `Graficos/`. Para trabajar de forma interactiva: `uv run jupyter lab`.

**Sobre los datos.** Los datos de la empresa son confidenciales y no están en este repositorio (ver
[`Dataset/README.md`](Dataset/README.md)). El script genera un dataset sintético (60 productos,
2011–2022) con la misma estructura de tablas, así el notebook corre de punta a punta, pero **sus
números no son los del paper**. Con acceso a la exportación real, poné las tablas `.DBF` en `Dataset/`
y corré el notebook sin el paso de datos sintéticos.

Para regenerar la figura del README y la imagen para redes: `uv run python scripts/make_figures.py`.

## Estructura

```text
Sales_Forecasting.ipynb   el pipeline completo (sin salidas)
scripts/                  generador de datos sintéticos, figuras del README
results/                  resultados agregados de la corrida del paper
Dataset/                  acá van los datos (no versionados)
Graficos/                 gráficos que genera el notebook (no versionados)
docs/figures/             figura del README e imagen para redes
```

## Cita

Ver la entrada BibTeX en el [README en inglés](README.md#citation) o [`CITATION.cff`](CITATION.cff).
La tesis que continúa este trabajo, con validación fuera de muestra (MASE) y SARIMA, está en
[hybrid-demand-forecasting](https://github.com/icaceresc/hybrid-demand-forecasting).

## Licencia

[MIT](LICENSE) para el código. Los datos de origen pertenecen a la empresa del caso de estudio y no se
distribuyen.
