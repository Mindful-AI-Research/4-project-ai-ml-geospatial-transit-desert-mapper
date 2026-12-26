# Situação dos testes e da execução

Espelho em inglês: [`test-status.md`](test-status.md). Atualizado em 18/12/2026. Este arquivo separa o que foi executado do que não foi.

## Última execução verificada

| Item | Resultado |
|---|---|
| Data | 18/12/2026, depois do patch que aprova 500, 800 e 1.000 m (126 aprovados antes do patch) |
| Comando | `PYTHONPATH=src python -m pytest -q --ignore=tests/unit/test_presentation_static.py` |
| Resultado | **129 aprovados, 5 pulados** |
| Unitários (`tests/unit`) | 117 aprovados |
| Integração (`tests/integration`) | 12 aprovados |
| Dados reais (`tests/real_data`) | 5 pulados quando a camada real não está no ambiente; rodam na máquina da autora |
| Ambiente | Python 3.12, cópia do repositório no commit `df0b8e8` mais o patch |

A contagem é a reproduzida pelo Claude numa cópia limpa do repositório. As execuções da própria autora ficam em `reports/tests/` quando salvas ali.

## Limites conhecidos

| Limite | Por que importa | Ação |
|---|---|---|
| `tests/unit/test_presentation_static.py` falha na coleta: lê `presentation/index.html`, que não existe mais | Sem `--ignore`, o `pytest` para com erro | Reescrever para os decks atuais ou remover |
| `.github/workflows/tests.yml` preparado, **ainda não executado no GitHub** | O status do CI é desconhecido até a primeira execução | Fazer o push, abrir a aba Actions e registrar o resultado aqui |
| Notebooks 00 a 05 executados pela autora no Google Colab | As saídas ficam em `notebooks_outputs/` | Manter junto dos notebooks |

## Vocabulário

| Palavra | Significa aqui |
|---|---|
| Escrito | O arquivo existe |
| Executado | O `pytest` rodou |
| Aprovado / reprovado / pulado | Resultados de uma execução, com data e comando |

## Como rodar

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
PYTHONPATH=src python -m pytest -q --ignore=tests/unit/test_presentation_static.py
```

Um teste que falha é informação, não veredito sobre o método. Corrija o teste ou o código; nunca enfraqueça uma regra (portão de aprovação, ausente ≠ zero, sem coluna de nota, sem minutos).

Resultado de análise baseada em dados abertos, sujeito a erros; não mede a qualidade do serviço de transporte nem substitui avaliação de campo.
