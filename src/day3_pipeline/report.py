from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def build_median_report(df: pd.DataFrame, output_dir: Path) -> Path:
    """Сводка медианы ВВП на душу по годам + график."""
    output_dir.mkdir(parents=True, exist_ok=True)

    median_by_year = (
        df.groupby("Year", as_index=False)["gdp_per_capita"].median().sort_values("Year")
    )

    chart_path = output_dir / "median_gdp_by_year.png"
    plt.figure(figsize=(10, 5))
    plt.plot(median_by_year["Year"], median_by_year["gdp_per_capita"], marker="o")
    plt.title("Медиана ВВП на душу населения по годам (учебный набор)")
    plt.xlabel("Год")
    plt.ylabel("ВВП на душу (медиана)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(chart_path, dpi=150)
    plt.close()

    return chart_path
