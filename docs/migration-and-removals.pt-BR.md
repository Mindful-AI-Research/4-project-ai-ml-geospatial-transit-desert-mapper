# Caminhos antigos, substituições e remoções propostas

Espelho em inglês: [`migration-and-removals.md`](migration-and-removals.md) (original). **Nada foi apagado, movido ou renomeado.** As linhas de remoção são propostas para a autora aplicar à mão, depois da revisão.

## Substituições (arquivo novo adicionado; antigo mantido)

| Caminho antigo (no repositório em `32acacd`) | Caminho novo | Por quê | Configuração duplicada ativa? |
|---|---|---|---|
| `.github/workflow/*.yml` (pasta no singular) | `.github/workflows/ci.yml` (plural) | O GitHub só lê `.github/workflows/`. Os quatro arquivos antigos da pasta no singular nunca rodaram | Depois de adicionados os novos, `ci.yml` é o único workflow ativo. A pasta antiga fica inerte |
| `.github/workflow/pages.yml` | `.github/workflows/pages.yml` | Mesmo conteúdo, na pasta que o GitHub lê. Só dispara em `site/**`, que não existe, então fica dormente | Ativo, mas dormente. Nada é publicado a menos que `site/` seja criada |
| `devcontainer.json` (raiz) | `.devcontainer/devcontainer.json` | Codespaces e VS Code leem `.devcontainer/`; o arquivo da raiz aponta para `apps/streamlit_app/app.py`, que não existe, e usa Python 3.11 | O antigo fica inerte |
| `README.md` (aponta para `README.pt_BR.md`, que não existe) | `README.md` reescrito e `README.pt-BR.md` adicionado | Botão de idioma quebrado; visual hospedado no Helipad removido; tabela de situação adicionada | O texto antigo está no histórico do Git |
| `requirements.txt` | `requirements.txt` (modificado), `requirements-dev.txt`, `requirements-notebooks.txt` | Bibliotecas não usadas saíram do runtime (scikit-learn, matplotlib, requests); ferramentas de teste foram para dev | Um único arquivo de runtime |
| `pytest.ini` | `pytest.ini` (modificado) | Acrescenta `pythonpath = src`, marcadores, e pula os testes `real_data` por padrão | Arquivo único |
| `docs/methodology_proposal_pt.md`, `docs/data-validation.md`, `assets/dataset-sources-and-downloads.md` | Mesmos caminhos, modificados | Correções documentais (reparo suspenso; sem corte extra; estado de execução) | |

## Remoções propostas (não feitas)

| Arquivo | Motivo | Risco se removido |
|---|---|---|
| `.github/workflow/python-app.yml`, `python-package-macOS.yml` | Modelos substituídos por `ci.yml`; nunca rodaram | Nenhum conhecido |
| `.github/workflow/publish-python-package.yml` | Workflow de publicação no PyPI para um projeto que não é pacote. **Não migrado** de propósito, para que nada possa publicar | Nenhum conhecido |
| `.github/workflow/pages.yml` | A cópia agora está em `workflows/` | Nenhum |
| `devcontainer.json` (raiz) | Substituído por `.devcontainer/devcontainer.json` | Nenhum |

## Inalterados de propósito

`src/data/prepare_ibge.py`, `data/raw/*`, `packages.txt`, `runtime.txt`, `LICENSE.md`, `assets/brand/*`, a pasta `briefing/`, `reports/validation/ibge_sectors_sao_paulo_report.json`.

## Não herdado do kit anterior

`min_population: 150`, `fillna(0)` para população, região única, pontuação combinada, limiares não aprovados, CSVs de resultados antigos, pastas de idioma com emoji.

## Espelhos pendentes

`docs/data-validation.md` (inglês) ainda precisa de `docs/data-validation.pt-BR.md`; o catálogo `assets/dataset-sources-and-downloads.md` e `data/raw/IBGE/README.md` ainda precisam de espelhos em português. Não escritos neste pacote.

## App movido para repositório próprio (28/11/2026)

O visualizador agora fica no [FabiWay](https://github.com/Mindful-AI-Research/5-project-ai-ml-geospatial-FabiWay-app). Neste repositório, apague à mão, se já subiu: `app/app.py`, `app/i18n.py`, `tests/unit/test_i18n.py`. O `requirements.txt` não lista mais `streamlit`; `ci.yml` e `.devcontainer/devcontainer.json` não mencionam mais o app. O novo estágio `app-bundle` (`python -m transit_deserts app-bundle`) escreve a pasta que o app lê.
