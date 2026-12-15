# Resultado da execução do pipeline: Transit Desert Mapper (REPO-4)

Data da execução: 2026-12-01 (UTC 10:07 a 10:09). Máquina: macOS arm64, Python 3.12.13, versão do código 0.1.0.

> Os números abaixo vêm de `reports/metrics/metrics_summary.json` e `reports/rankings/rankings_status.json`. O próprio JSON informa que foram gerados pelo código na máquina e que isso **não valida o resultado analítico**. Revisão humana pendente.

## 1. Parâmetros usados

| Parâmetro | Valor | Status |
|---|---|---|
| served_threshold_m | 400 m | approved |
| distance_boundary | inclusive | approved |
| service_window | 2026-11-24 (terça), 06:00:00 a 09:00:00 | approved |
| frequency_role | min_departures_per_stop = 1 | approved |
| uniform_distribution_hypothesis | - | approved |
| ranking_distance_basis | radial | approved |
| ranking_tie_breakers | ver seção 5 | approved (ver pendência) |
| walking_speed_kmh | - | **pending** |

Tempos de caminhada não foram calculados (`"minutes": "not computed"`).

## 2. Entradas

- Setores IBGE (Censo 2022), município de São Paulo (CD_MUN 3550308): 27.301 de 103.620 setores do estado, reprojetados de EPSG:4674 para EPSG:31983.
- GTFS SPTrans: `data/raw/SPTrans/sptrans_gtfs.zip` (SHA-256 `4c34deb6...ec54aec2`).
- Setores processados: SHA-256 `4350467b...0946a442`.
- Geometrias inválidas no IBGE: 3 (autointerseção de anel), **não reparadas**; excluídas do cálculo de cobertura territorial.

## 3. GTFS na janela

- Paradas: 22.273 no total, 22.119 com serviço na janela (elegíveis).
- Viagens ativas: 2.268. Serviços ativos: 3.
- Linhas de stop_times ativas: 99.120. Execuções de frequência: 173.760.
- Passagens na janela: 1.314.409.

## 4. Resultados com limiar de 400 m

**Resultado A: população (ponto representativo do setor, binário)**

| Indicador | Valor |
|---|---|
| Setores | 27.301 |
| Setores com população positiva | 26.889 |
| Setores com população registrada zero | 412 |
| População registrada total | 11.451.999 |
| População em setores atendidos | 11.307.881 (98,74%) |
| População em setores não atendidos | 144.118 |

Não representa cobertura de pessoas, e sim o atendimento do ponto representativo de cada setor.

**Resultado B: território (união das áreas de influência)**

| Indicador | Valor |
|---|---|
| Setores usados | 27.298 |
| Setores excluídos por geometria | 3 |
| Área total | 1.519.983.323 m2 |
| Área coberta | 995.556.505 m2 |
| Cobertura ponderada por área | 65,50% |

Ponderada por área, sem peso populacional; não representa desigualdade populacional.

## 5. Rankings

- Acessibilidade: 26.889 setores ranqueados (elegibilidade: v0001 > 0). Desempates: `dist_nearest_eligible_stop_m` (desc), `v0001` (desc), `CD_SETOR` (asc).
- Pessoas afetadas: 26.886 setores ranqueados. Desempates: `estimated_people_unserved` (desc), `dist_nearest_eligible_stop_m` (desc), `CD_SETOR` (asc). Estimativa agregada sob distribuição uniforme, nunca contagem exata.
- Ordem determinística nos dois.
- Topo da acessibilidade: setores rurais de Marsilac, a 9.162 m, 6.238 m e 5.665 m da parada elegível mais próxima.

## 6. Correções feitas nesta execução

1. `service_date` trocado de 2026-11-09 para 2026-11-24 em `parameters.yaml` e `scenarios_exploratory.yaml`.
2. Em `parameters.yaml`, linhas 48 e 57, a coluna de desempate `distance_m` foi trocada por `dist_nearest_eligible_stop_m` (nome real gravado em `metrics.py`). Backup: `config/parameters.yaml.bak`.
3. `metrics` e `rankings` rodados com `--overwrite`; `map` e `app-bundle` regenerados depois do ranking.
4. Execução com `PYTHONPATH=src`, pois não há `pyproject.toml` nem `setup.py`.

## 7. Limitações e pendências

- 98,7% atendido com `min_departures_per_stop = 1` mede existência de ao menos uma partida, não qualidade do serviço.
- Todas as 2.268 viagens ativas são de frequência; conferir a contagem de partidas.
- Conferir `calendar_dates.txt` para exceções em 2026-11-24.
- `ranking_tie_breakers`: a descrição diz "Proposed in docs, not approved", mas o status é `approved`. Corrigir um dos dois.
- `walking_speed_kmh` segue pendente; sem tempos de caminhada.
- Pasta não é repositório git (`git_commit: null`). Sem push nem sincronização dos repos 4 e 5 antes da revisão.
- Apagar ou ignorar `config/parameters.yaml.bak`.

## 8. Arquivos gerados

- `data/processed/`: `ibge_sectors_sao_paulo_epsg31983.gpkg`, `sector_metrics_epsg31983.gpkg`, `sector_metrics.csv`, `map/index.html`
- `reports/metrics/metrics_summary.json`
- `reports/rankings/`: `rankings_status.json`, `ranking_accessibility.csv`, `ranking_people_affected.csv`
- `bundle/`: parameter_status, files_present, rankings_status, rankings CSV, map/index.html, bundle_manifest
