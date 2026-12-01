# Licenças e atribuição

Espelho em inglês: [`licenses.md`](licenses.md) (original). Escrito em 2026-11-23. É um inventário, **não uma avaliação jurídica**.

## Código e ativos incluídos

| Item | Licença | Evidência |
|---|---|---|
| Código deste repositório | MIT | `LICENSE.md` do repositório |
| MapLibre GL JS 5.6.0 (`vendor/maplibre-gl/`) | BSD-3-Clause | `vendor/maplibre-gl/LICENSE.txt`, copiado junto |
| Dependências Python (pandas, numpy, geopandas, pyogrio, shapely, scipy, pyyaml; pytest, ruff) | Licenças permissivas, até onde sei | Não conferido com os metadados instalados. Depois de instalar, rode `python -m pip show <pacote>` e registre aqui |

## Dados

| Dado | Termos | Estado |
|---|---|---|
| Malha de setores do Censo 2022 (IBGE) | Dados abertos do IBGE. Termos exatos e citação exigida: Desconhecido nos materiais fornecidos | Pendente: ler os termos na página do IBGE e registrá-los |
| GTFS da SPTrans | Termos da publicação de dados abertos da SPTrans: Desconhecido nos materiais fornecidos | Pendente. A data do feed também é desconhecida |
| Camadas do GeoSampa | Data da fonte e licença: Desconhecido nos materiais fornecidos | Pendente |
| GTFS da ARTESP | Permissão de redistribuição pendente de confirmação com a ARTESP | Não baixado; não redistribuir |
| Extrato do OpenStreetMap | ODbL; atribuição "OpenStreetMap contributors" | Não baixado |

## Regras para este repositório

Dados brutos e processados grandes não são versionados. Qualquer coisa redistribuída (por exemplo, em uma Release) precisa ter seus termos registrados aqui antes. O mapa não incorpora mapa-base nem carrega tiles externos, então hoje nenhum termo de provedor de tiles se aplica.

## Ferramentas citadas neste projeto (não instaladas)

Humanizer (MIT), skills de Matt Pocock (MIT), VoiceStudio (AGPL-3.0-only, com termos de modelo separados). Veja [`tools-evaluation.pt-BR.md`](tools-evaluation.pt-BR.md).
