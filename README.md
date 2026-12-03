# Transactional Demand Models & the Pandemic

<img src="docs/flags/gb.svg" width="20" alt="English"> **English** · <img src="docs/flags/py.svg" width="20" alt="Español"> [Español](README.es.md)

Code for the paper **"Construcción de modelos predictivos en el sector ferretero a partir de datos
transaccionales: efectos de la pandemia"** (*Building predictive models in the hardware sector from
transactional data: effects of the pandemic*), presented as a featured talk at CACIC 2025.

Does the COVID-19 shock spoil demand models built from a distributor's sales history? Using 12 years
of transactions of a wholesale hardware distributor, we fit simple per-SKU models (linear, quadratic,
KNN) on several versions of the data, with and without the pandemic months and with and without
outlier filtering, and compare how many products each version can describe well.

![Leaving the pandemic months out raises the number of SKUs with R² ≥ 0.6](docs/figures/key_result.png)

## Key results

Counts of SKUs (last 48 months of history, monthly units) where the winning model reaches an
in-sample R² ≥ 0.6:

| Dataset | Pandemic months | Outlier filter | SKUs modelled | R² ≥ 0.6 | KNN / Quadratic / Linear |
|---|---|---|---:|---:|---|
| `N_48_P` | included | none | 2,660 | 308 | 298 / 9 / 1 |
| `N_48_NP` | excluded | none | 2,583 | 338 | 248 / 83 / 7 |
| `F_48_P` | included | IQR | 2,660 | 303 | 270 / 9 / 24 |
| `F_48_NP` | excluded | IQR | 2,568 | **361** | 240 / 92 / 29 |

- Removing the pandemic months increases the well-fitted SKUs by 10% on natural data (308 → 338) and
  by 19% after IQR filtering (303 → 361).
- With the pandemic included, KNN wins almost all well-fitted SKUs. Without the pandemic months the
  quadratic model wins far more often (9 → 83 on natural data, 9 → 92 after filtering).
- At most 14% of the SKUs reach R² ≥ 0.6 in any version: most of the assortment is noisy at the
  monthly level.

These numbers come from the run of [`Sales_Forecasting.ipynb`](Sales_Forecasting.ipynb) on the real
data used for the paper; they are stored in [`results/model_winners_by_dataset.csv`](results/model_winners_by_dataset.csv).

## Method

One notebook, [`Sales_Forecasting.ipynb`](Sales_Forecasting.ipynb) (comments in Spanish):

1. **Load and clean.** Join sales headers, sales lines and the product master; unify product codes
   that changed over time; aggregate units per SKU and month (January 2011 – December 2022).
2. **Build datasets.** Natural (`N`) or IQR-filtered (`F`) × all history (`T`) or SKUs sold in each of
   the last 4 years (`48`) × with (`P`) or without (`NP`, up to February 2020) the pandemic. SKUs need
   at least 4 monthly observations.
3. **Fit per SKU.** Linear vs quadratic regression on the month index (best in-sample R² wins), then
   that winner vs KNN regression (k = 3). R², MAE and RMSE are recorded.
4. **Compare.** Winners per dataset, with and without the R² ≥ 0.6 threshold; trend direction of
   well-fitted SKUs; plots of the best fits.

## Reproduce

Requirements: [uv](https://docs.astral.sh/uv/). uv installs Python 3.12 and the pinned versions in
[`uv.lock`](uv.lock).

```bash
git clone https://github.com/icaceresc/transactional-demand-models.git
cd transactional-demand-models
uv sync                                         # create .venv from uv.lock
uv run python scripts/make_synthetic_data.py    # synthetic data in Dataset/
uv run jupyter nbconvert --to notebook --execute Sales_Forecasting.ipynb --output-dir outputs/executed
```

The run takes about one minute. The executed notebook goes to `outputs/executed/` and the plots to
`Graficos/`. To work interactively: `uv run jupyter lab`.

**About the data.** The company's data is confidential and is not in this repository (see
[`Dataset/README.md`](Dataset/README.md)). The script generates a synthetic dataset (60 products,
2011–2022) with the same table layout, so the notebook runs end to end, but **its numbers are not the
paper's results**. With access to the real export, put the `.DBF` tables in `Dataset/` and run the
notebook without the synthetic data step.

Regenerate the README figure and the social preview: `uv run python scripts/make_figures.py`.

## Repository structure

```text
Sales_Forecasting.ipynb   the full pipeline (outputs cleared)
scripts/                  synthetic data generator, README figures
results/                  aggregate results of the paper run
Dataset/                  place the data here (not versioned)
Graficos/                 plots written by the notebook (not versioned)
docs/figures/             README figure and social preview
```

## Citation

```bibtex
@inproceedings{caceres2025transactional,
  author    = {Cáceres, Isaias and Amarilla, Maximiliano and Richer, Luis},
  title     = {Construcción de modelos predictivos en el sector ferretero a partir de datos
               transaccionales: efectos de la pandemia},
  booktitle = {Congreso Argentino de Ciencias de la Computación (CACIC 2025)},
  year      = {2025}
}
```

Affiliations: Universidad Paraguayo Alemana; SRH University. Machine-readable metadata:
[`CITATION.cff`](CITATION.cff). The follow-up thesis, with out-of-sample validation (MASE) and SARIMA,
is in [hybrid-demand-forecasting](https://github.com/icaceresc/hybrid-demand-forecasting).

## License

[MIT](LICENSE) for the code. The source data belongs to the case-study company and is not distributed.
