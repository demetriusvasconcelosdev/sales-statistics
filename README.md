# Estatística para Devs

Summarize monthly sales with a mean line and a bar chart.

## Run locally

Use Python 3.12 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python analyze.py
python analyze.py path/to/data.csv
```

The default run uses a reproducible demo dataset. Pass a CSV to replace it. Use month and sales columns.

Results are written to `output/`. Synthetic examples illustrate the technique only. Do not use demo results to make real-world decisions.

## Project structure

The CLI supplies input data, chart rendering and the output directory. The analysis workflow uses a separate domain contract to validate records before generating artifacts.

## Verification

Run `python -m unittest discover -s tests` and `python analyze.py` from the repository root.

<!-- fluxo -->
## Análise com dados de demonstração

As barras representam as vendas mensais. A linha vermelha marca a média dos doze meses e facilita identificar os períodos acima e abaixo dela.

Execute `python analyze.py` sem argumentos para usar a amostra incluída ou gerada pelo projeto. A execução produz `output/chart.png` e grava o resumo em `output/summary.csv`.

**1. Vendas mensais e média do período**

![Vendas mensais e média do período](docs/fluxo/1.png)
<!-- /fluxo -->
