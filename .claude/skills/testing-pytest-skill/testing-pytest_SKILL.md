---
name: testing-pytest
description: How to run, read and extend the pytest suite of this repository (unit, integration, real_data), with the exact commands and what each result means. Use whenever the user asks to run the tests, to read a test output, to add a test, or to report test status.
---

# 🇬🇧 Testing with pytest

## Commands (run from the repository root)

```bash
pip install -r requirements-dev.txt
python -m pytest -q --ignore=tests/unit/test_presentation_static.py
```

- `pytest.ini` deselects the `real_data` tests by default (`-m "not real_data"`). The count "deselected" in the summary is those tests.
- `tests/unit/test_presentation_static.py` checks the old 15-slide deck and is run separately, only when the presentation file is present.
- Real data (needs the files in `data/processed`): `python -m pytest -m real_data tests/real_data`.
- The CLI needs `PYTHONPATH=src`; pytest does not, because `tests/conftest.py` adds `src` to `sys.path`.

## Rules

- All fixtures are synthetic (identifiers start with `SYN`). Never put real São Paulo data or real results in a test.
- Do not loosen an assertion to make a test pass. A failure means the inputs, the parameters or the code changed: report it.
- Report only numbers that appear in the real output of the run, with the date. Never write a test count from memory.
- A parameter is usable only with `status: approved`, a non-null `value` and a filled `approved_on` in `config/parameters.yaml`. Tests that need approved parameters write their own temporary YAML; they never edit the real file.
- Markers are registered in `pytest.ini` (`integration`, `real_data`). `--strict-markers` makes an unregistered marker a collection error.

## Recording a run

```bash
python -m pytest -q --ignore=tests/unit/test_presentation_static.py 2>&1 | tee reports/tests/test_results_$(date +%F).txt
```

Reference run (2026-12-15): 126 passed, 5 deselected.

# 🇧🇷 Testes com pytest

## Comandos (a partir da raiz do repositório)

```bash
pip install -r requirements-dev.txt
python -m pytest -q --ignore=tests/unit/test_presentation_static.py
```

- O `pytest.ini` desmarca os testes `real_data` por padrão (`-m "not real_data"`). A contagem "deselected" no resumo são esses testes.
- `tests/unit/test_presentation_static.py` confere o deck antigo de 15 slides e é executado à parte, só quando o arquivo da apresentação existir.
- Dados reais (precisa dos arquivos em `data/processed`): `python -m pytest -m real_data tests/real_data`.
- A CLI precisa de `PYTHONPATH=src`; o pytest não, porque `tests/conftest.py` acrescenta `src` ao `sys.path`.

## Regras

- Todas as fixtures são sintéticas (identificadores começam com `SYN`). Nunca ponha dados reais de São Paulo nem resultados reais em um teste.
- Não afrouxe uma verificação para fazer o teste passar. Uma falha significa que mudaram as entradas, os parâmetros ou o código: informe.
- Informe só números que aparecem na saída real da execução, com a data. Nunca escreva uma contagem de testes de memória.
- Um parâmetro só é usável com `status: approved`, `value` não nulo e `approved_on` preenchido em `config/parameters.yaml`. Os testes que precisam de parâmetros aprovados escrevem o próprio YAML temporário; nunca editam o arquivo real.
- Os marcadores estão registrados em `pytest.ini` (`integration`, `real_data`). Com `--strict-markers`, um marcador não registrado vira erro de coleta.

## Registrar uma execução

```bash
python -m pytest -q --ignore=tests/unit/test_presentation_static.py 2>&1 | tee reports/tests/test_results_$(date +%F).txt
```

Execução de referência (2026-12-15): 126 passed, 5 deselected.
