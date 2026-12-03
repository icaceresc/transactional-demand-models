"""Build the README figure and the GitHub social preview from the paper's results.

Input: results/model_winners_by_dataset.csv, the aggregate counts printed by the original
run of Sales_Forecasting.ipynb on the real data (number of SKUs won by each model per
dataset, and how many of them reach an in-sample R² >= 0.6). No product-level data.

Output:
    docs/figures/key_result.png       README figure
    docs/figures/social_preview.png   1280 x 640 image for GitHub's social preview

Usage:
    uv run python scripts/make_figures.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "figures"

TEXT = "#191919"
TEXT_2 = "#666666"
GRID = "#e5e5e5"
MODELS = ["KNN", "Linear", "Quadratic"]  # fixed categorical order (palette validated)
COLORS = {"KNN": "#257de0", "Linear": "#00b894", "Quadratic": "#f2a600"}
GROUPS = [  # (outlier filter, pandemic months) in display order
    ("none", "included"), ("none", "excluded"), ("IQR", "included"), ("IQR", "excluded"),
]


def load() -> pd.DataFrame:
    df = pd.read_csv(ROOT / "results" / "model_winners_by_dataset.csv")
    return df.pivot_table(index=["outlier_filter", "pandemic_months"], columns="model",
                          values="skus_won_r2_ge_0.6", aggfunc="sum").reindex(GROUPS)[MODELS]


def draw(ax, table: pd.DataFrame, fs: float, legend: bool = True) -> None:
    xs = [0, 1, 2.6, 3.6]
    bottoms = [0] * len(xs)
    for model in MODELS:
        vals = table[model].tolist()
        ax.bar(xs, vals, bottom=bottoms, width=0.72, color=COLORS[model], label=model,
               edgecolor="white", linewidth=2)
        for x, b, v in zip(xs, bottoms, vals):
            if v >= 20:
                ax.text(x, b + v / 2, str(v), ha="center", va="center", fontsize=fs * 0.85, color=TEXT)
        bottoms = [b + v for b, v in zip(bottoms, vals)]
    for x, total in zip(xs, bottoms):
        ax.text(x, total + 6, f"{total}", ha="center", va="bottom", fontsize=fs, fontweight="bold", color=TEXT)
    ax.set_xticks(xs, ["With\npandemic", "Without\npandemic"] * 2, fontsize=fs * 0.9, color=TEXT)
    for x, label in [(0.5, "Natural data"), (3.1, "IQR outlier filter")]:
        ax.text(x, -0.2, label, transform=ax.get_xaxis_transform(), ha="center", va="top",
                fontsize=fs, color=TEXT_2)
    ax.set_ylim(0, max(bottoms) * 1.15)
    ax.set_ylabel("SKUs with R² ≥ 0.6", fontsize=fs * 0.9, color=TEXT_2)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=TEXT_2, length=0)
    if legend:
        ax.legend(title="Winning model", frameon=False, fontsize=fs * 0.85, title_fontsize=fs * 0.85,
                  loc="upper left", bbox_to_anchor=(1.0, 1.0))


def key_result(table: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=150)
    fig.patch.set_facecolor("white")
    totals = table.sum(axis=1).tolist()
    fig.suptitle("Leaving the pandemic months out raises the number of well-fitted SKUs",
                 x=0.02, ha="left", fontsize=14, fontweight="bold", color=TEXT)
    fig.text(0.02, 0.885, f"Natural data {totals[0]} → {totals[1]} SKUs; IQR-filtered {totals[2]} → {totals[3]} SKUs "
             "(last 48 months of sales history, monthly units)", fontsize=10.5, color=TEXT_2)
    draw(ax, table, 11)
    fig.text(0.02, 0.015, "Each SKU is fitted with linear, quadratic and KNN (k=3) regressions on month index; "
             "the model with the highest in-sample R² wins.", fontsize=8.5, color=TEXT_2)
    fig.tight_layout(rect=[0, 0.04, 1, 0.86])
    fig.savefig(OUT / "key_result.png", facecolor="white")
    plt.close(fig)


def social_preview(table: pd.DataFrame) -> None:
    fig = plt.figure(figsize=(12.8, 6.4), dpi=100)
    fig.patch.set_facecolor("white")
    fig.text(0.05, 0.86, "Transactional demand models & the pandemic", fontsize=26,
             color=TEXT, fontweight="bold")
    fig.text(0.05, 0.79, "Linear · Quadratic · KNN per SKU on 12 years of hardware-distribution sales",
             fontsize=15, color=TEXT_2)
    fig.text(0.05, 0.735, "Featured presentation, CACIC 2025", fontsize=15, color=TEXT_2)
    ax = fig.add_axes([0.12, 0.17, 0.62, 0.48])
    draw(ax, table, 13)
    fig.savefig(OUT / "social_preview.png", facecolor="white")
    plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    table = load()
    key_result(table)
    social_preview(table)
    print(f"Figures written to {OUT}")


if __name__ == "__main__":
    main()
