# Day 3 · Промышленный Python — Data Pipeline. Выполнено: Липская Е.Ю., Абдуллаев Р.И.

Учебный устанавливаемый пакет для обработки открытых данных (население + ВВП на душу населения).

## Что внутри

- Устанавливаемый пакет в `src/day3_pipeline` (`pyproject.toml`)
- Конфигурация через переменные окружения
- Именованные логи и собственные исключения
- Тесты (включая мок HTTP)
- Очистка данных с проверкой уникальности ключа `Code + Year`
- Объединение двух источников → Parquet + график медианы ВВП
- Настроены Ruff, mypy и pre-commit

## Установка

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Запуск

Положите CSV в `data/` (или задайте пути через `POPULATION_CSV` / `GDP_CSV`):

```powershell
day3-pipeline
```

Результаты появятся в `output/`:
- `country_year.parquet`
- `median_gdp_by_year.png`
- `summary.txt`

## Проверки

```powershell
python -m pytest -q
ruff check .
ruff format --check .
mypy src/day3_pipeline
```

## Источники данных

- Население: https://ourworldindata.org/grapher/population.csv
- ВВП на душу: https://ourworldindata.org/grapher/gdp-per-capita-worldbank.csv

**Важно:** медиана по годам — учебное описание набора, а не оценка «мирового ВВП». Состав стран меняется по годам.
