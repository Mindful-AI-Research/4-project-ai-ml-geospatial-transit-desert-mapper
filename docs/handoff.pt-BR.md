# Passagem de bastão (independente de qualquer conversa ou memória)

Espelho em inglês: [`handoff.md`](handoff.md) (original). Escrito em 2026-11-23. Tudo o que é preciso para continuar está no repositório e neste arquivo.

## 1. O que é este projeto

São Paulo Transit Desert Mapper (projeto técnico) / FabiWay (protótipo do app). Repositório: `Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper`. Commit-base usado no pacote de atualização: `32acacd` (branch `main`). Prazo registrado do projeto: 2026-12-05.

## 2. Três coisas que não podem ser confundidas

| Coisa | O que é | Estado |
|---|---|---|
| **Execução anterior, relatada pelo Claude** | O `src/data/prepare_ibge.py` e as verificações por trás de `docs/data-validation.md` foram executados no ambiente de revisão do Claude em 2026-11-19 | Relatada, **não reproduzida** pela autora |
| **Seu relatório** | `reports/validation/ibge_sectors_sao_paulo_report.json` e os números nos docs (27.301 setores; soma 11.451.999; 412 zeros como 373/1/32/6; 3 geometrias inválidas) | Existe; não verificado localmente |
| **Nova versão preparada (este pacote)** | `src/transit_deserts/`, `config/`, `tests/`, `app/`, `notebooks/`, `presentation/`, `report/`, docs | Escrita e verificada só estaticamente; **nada executado** |

Registro exato: **Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária.**

## 3. Decisões aprovadas (não reabrir sem pedido explícito)

Município inteiro (urbano e rural); a análise populacional é o resultado principal, a cobertura territorial é a comparação; `v0001` = "Total de pessoas"; ausente não é zero; zeros preservados sem imputação e rotulados "população registrada igual a zero"; elegibilidade dos rankings `v0001 > 0` sem corte adicional; dois rankings separados, sem pontuação combinada nem pesos.

## 4. Pendentes (nenhum valor fixado em lugar algum do código)

Limiar de distância (candidatos 400/500/800/1.000 m) e fronteira inclusiva/exclusiva; velocidade de caminhada (candidatas 3,6/4,8/5,4 km/h); janela de serviço do GTFS; papel da frequência; distância radial como base dos rankings; hipótese de distribuição uniforme; desempates; tratamento das 3 geometrias inválidas (**reparo suspenso**: autorizado uma vez para uma cópia derivada, adiado, não executado; exige nova autorização específica). Sem velocidade aprovada: "Conversão em minutos não realizada: velocidade de caminhada pendente de aprovação."

## 5. Como o código protege as decisões

`config/parameters.yaml`: um parâmetro só é usável com `status: approved`, `value` não nulo e `approved_on`. Qualquer outra coisa gera um bloqueio que para só a etapa dependente (código de saída 2). Os cenários exploratórios ficam em `config/scenarios_exploratory.yaml` e são rotulados `exploratory_not_approved`; nunca alteram a configuração principal. Há testes para cada regra (escritos, não executados).

## 6. O que foi e o que não foi feito (2026-11-23)

Feito: arquivos escritos em ambiente isolado; `ruff` (F, E9) em `src`, `tests`; leitura sintática de Python, JSON, YAML; verificação de sintaxe JavaScript (`node --check`) do script da apresentação e do script do modelo do mapa; geração do PDF do relatório a partir de HTML estático; importação pontual de `app/i18n.py` (arquivo só de dados) para comparar as chaves em inglês e português.
Não feito: instalação de dependências, `pytest` (coleta ou execução), pipeline, notebooks, app, `prepare_ibge.py`, abrir qualquer HTML em navegador, GitHub Actions, commit, push, Release, publicação, reparo de geometria, alteração de configurações, instruções do projeto ou memória persistente.

## 7. Apresentação e notas de fala

`presentation/index.html`: 15 slides (ordem CRISP-DM; as 7 perguntas do professor no slide 2), inglês por padrão, português na tecla `L`. O painel 💡 Insight (`P` ou `N`) traz a fala completa de cada slide e aparece **na mesma janela**, então ficam visíveis se você a compartilhar. Um mecanismo de notas privadas durante a projeção **não está implementado nem testado**; use o roteiro impresso `presentation/oral-script.pt-BR.md` (ou `.md` para inglês). Sem áudio, sem música, sem serviço externo. O PDF dos slides **não** foi gerado (exige navegador): no navegador use o botão PDF (imprimir, "Salvar como PDF"). Os PDFs do relatório em `report/` foram gerados a partir de HTML estático.

## 8. Primeira ação prática

Siga `docs/mac-guide.pt-BR.md`, passos 1 a 8 (caminho mínimo), e preencha a tabela da Parte F. Depois decida os parâmetros pendentes, um a um.

## 9. Pendências fora dos parâmetros

Espelhos em português escritos em 2026-11-24 (`docs/data-validation.pt-BR.md`, `assets/dataset-sources-and-downloads.pt-BR.md`, `data/raw/IBGE/README.pt-BR.md`). Total primário do IBGE com versão e data; data e completude do GTFS; licenças do GeoSampa e da ARTESP; a ferramenta chamada "Laya" (falta o link); confirmação das exigências não verificadas do professor; situação do PL 2338/2023 na Câmara; abrir e testar cada HTML em navegador.

## 10. Não commitar nem enviar

`.venv/`, `data/raw/IBGE/*.tar.gz` e `.gpkg`, `data/processed/`, `.pytest_cache/`, `__pycache__/`, qualquer `.env`. O novo `.gitignore` já os exclui. Não apague o antigo `.github/workflow/` nem o `devcontainer.json` da raiz sem revisar `docs/migration-and-removals.pt-BR.md`.
