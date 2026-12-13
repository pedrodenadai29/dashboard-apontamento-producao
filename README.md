# Production Tracking Dashboard

[Português (Brasil)](README.pt-BR.md) · [Automated checks](https://github.com/pedrodenadai29/dashboard-apontamento-producao/actions) · [Visual portfolio](https://github.com/pedrodenadai29/pedrodenadai29/blob/main/docs/portfolio-previews.md)

## Overview

Local Python/Dash dashboard that tracks product movement across manufacturing stages, displays progress metrics and records transfer history. Published examples are synthetic.

## Features

- Sector-based product display and text search; manual transfer to the next stage.
- Totals, work in progress, completed products and progress percentage.
- Timestamped movement history and Excel export; reset to the initial workbook.

## Visual demonstration

![Production tracking dashboard — synthetic example](docs/demo-preview.jpg)

The reviewed local example uses nine fictional products.

## Technology stack

Python, Dash, Dash Bootstrap Components, Pandas, OpenPyXL, external Bootstrap and Font Awesome assets. Local Excel persistence.

## Installation and usage

Requires Python 3.8+ as documented and a compatible dependency environment.

```bash
python -m pip install -r requirements.txt
python APONTAMENTO-DE-PRODUTOS.py
```

Open `http://127.0.0.1:8050`. Input workbook `apontamento-inicial.xlsx` has no header: first column contains the configured sector name; subsequent columns contain product IDs. Keep leading-zero IDs as text. The fixed stages are base assembly, painting, final finishing, shipping and released product (use their actual Portuguese names in the workbook). Set `APONTAMENTO_ARQUIVO_INICIAL` or `APONTAMENTO_DIRETORIO` to override the defaults. Generated files are `historico_movimentacoes.xlsx` and `apontamento_final.xlsx`.

## Data, security and limitations

This local demonstration has no authentication, multi-user database, or automatic ERP/APS integration. The production sequence is fixed. Debug mode is disabled by default (`APONTAMENTO_DEBUG=1` enables it for local development). Do not expose it on a network without additional controls. Real data must remain outside Git; removal from the current tree does not erase history.

## Project documentation

[Initial workbook](apontamento-inicial.xlsx) · [Main script](APONTAMENTO-DE-PRODUTOS.py) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md)

The original Portuguese documentation is preserved in [README.pt-BR.md](README.pt-BR.md), including additional configuration details and limitations.
