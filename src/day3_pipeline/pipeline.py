import logging
from pathlib import Path

import pandas as pd

from day3_pipeline.cleaner import clean_indicator
from day3_pipeline.config import Settings
from day3_pipeline.loader import load_gdp, load_population
from day3_pipeline.report import build_median_report
from day3_pipeline.storage import save_parquet

logger = logging.getLogger(__name__)


def run(settings: Settings) -> None:
    logger.info("Загрузка населения из %s", settings.population_csv)
    population = load_population(settings.population_csv)
    logger.info("Загрузка ВВП из %s", settings.gdp_csv)
    gdp = load_gdp(settings.gdp_csv)

    population = clean_indicator(population, "population")
    gdp = clean_indicator(gdp, "gdp_per_capita")

    merged = population.merge(gdp, on=["Code", "Year"], how="inner")
    logger.info("После объединения: %d строк", len(merged))

    output_dir = settings.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    parquet_path = output_dir / "country_year.parquet"
    save_parquet(merged, parquet_path)
    logger.info("Сохранён Parquet: %s", parquet_path)

    chart_path = build_median_report(merged, output_dir)
    logger.info("График сохранён: %s", chart_path)

    # Краткая сводка
    summary_path = output_dir / "summary.txt"
    summary_path.write_text(
        f"Строк после очистки и объединения: {len(merged)}\n"
        f"Лет в данных: {merged['Year'].nunique()}\n"
        f"Стран: {merged['Code'].nunique()}\n",
        encoding="utf-8",
    )
