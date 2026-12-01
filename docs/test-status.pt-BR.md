# Estado de testes e execução

Espelho em inglês: [`test-status.md`](test-status.md) (original). Escrito em 2026-11-23. Este arquivo separa o que existe do que aconteceu. **Nenhum teste foi executado.**

## Vocabulário

| Palavra | Significa aqui |
|---|---|
| Escrito | O arquivo existe |
| Revisado | Lido de novo por uma pessoa ou pelo autor deste pacote |
| Coletado | O `pytest` listou os testes sem erros. **Não feito** |
| Executado | O `pytest` rodou os testes. **Não feito** |
| Aprovado / reprovado / pulado | Resultados de uma execução. **Não existem** |

## O que foi de fato feito (2026-11-23, ambiente de revisão, não o Mac da autora)

| Verificação | Resultado | O que prova | O que não prova |
|---|---|---|---|
| `ruff check --select F,E9` em `src`, `tests`, `app` | Nenhum achado | Sem erros de sintaxe, nomes indefinidos ou imports não usados | Que algum teste passe ou que a lógica esteja certa |
| `ast.parse` do Python em todos os arquivos de teste | Analisados | Sintaxe | Nada sobre comportamento |
| Leitura JSON dos 3 notebooks | Válidos; sem saídas | Estrutura | Que as células rodem |
| Leitura YAML/JSON de `config/*.yaml`, workflow, devcontainer | Analisados | Estrutura | Que o GitHub aceite o workflow |

Inspeção estática não é execução em navegador nem execução de testes.

## Não feito

Instalar dependências; `pytest` (coleta ou execução); executar o pipeline, os notebooks, o app ou o `prepare_ibge.py`; abrir os HTML em navegador; execução do GitHub Actions.

## Inventário dos testes (escritos)

| Pasta | Arquivos | Dados |
|---|---|---|
| `tests/unit/` | `test_config`, `test_validation`, `test_gtfs`, `test_spatial`, `test_metrics`, `test_rankings`, `test_audit`, `test_sensitivity`, `test_app_bundle`, `test_presentation_static` | Fixtures sintéticas pequenas (ids `SYN_*`) |
| `tests/integration/` | `test_pipeline_synthetic` | GeoPackage e zip GTFS sintéticos em pasta temporária |
| `tests/real_data/` | `test_real_sectors` | Camada real; pula se ausente; compara com os valores registrados (27.301 setores; soma 11.451.999; 412 zeros como 373/1/32/6; 3 ids inválidos) |

Os 16 testes do kit anterior **não** foram trazidos: codificavam população mínima, pontuação combinada e região única, o que contradiz decisões aprovadas.

## O que esperar na primeira execução real

Os testes foram escritos sem serem rodados, então alguns podem falhar por detalhes (comportamento de uma versão do pandas, texto de uma mensagem). Uma falha é informação, não um veredito sobre o método. Corrija o teste ou o código, nunca enfraquecendo uma regra (portão de aprovação, ausente ≠ zero, nenhuma coluna de pontuação, nenhum minuto).

## Como executar (no Mac)

Veja [`mac-guide.pt-BR.md`](mac-guide.pt-BR.md), passos 5 e 6.
