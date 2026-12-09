from pathlib import Path

import pandas as pd

from day3_pipeline.cleaner import clean_indicator
from day3_pipeline.config import Settings
from day3_pipeline.pipeline import run


def test_pipeline_runs_on_tiny_data(tmp_path: Path):
    pop = pd.DataFrame(
        {
            "Code": ["USA", "DEU"],
            "Year": [2020, 2020],
            "Population": [100, 80],
        }
    )
    gdp = pd.DataFrame(
        {
            "Code": ["USA", "DEU"],
            "Year": [2020, 2020],
            "GDP per capita": [60000, 50000],
        }
    )
    pop_path = tmp_path / "population.csv"
    gdp_path = tmp_path / "gdp.csv"
    pop.to_csv(pop_path, index=False)
    gdp.to_csv(gdp_path, index=False)

    settings = Settings(
        population_csv=pop_path,
        gdp_csv=gdp_path,
        output_dir=tmp_path / "out",
        log_level="INFO",
    )
    run(settings)

    assert (tmp_path / "out" / "country_year.parquet").exists()
    assert (tmp_path / "out" / "median_gdp_by_year.png").exists()
