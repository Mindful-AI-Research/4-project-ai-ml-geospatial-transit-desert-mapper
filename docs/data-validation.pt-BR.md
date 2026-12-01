# Registro de validação dos dados

Espelho em inglês: [`data-validation.md`](data-validation.md) (original).

Escopo: verificações efetivamente realizadas nos dados de entrada do Mapeador de Desertos de Transporte de São Paulo, entre 2026-11-19 e 2026-11-20,
em um ambiente de revisão em nuvem (não na máquina da proprietária). Checkout do repositório: `c8ef414`; branch `main` obtida em `0feb9d4`.
Este registro informa o que foi verificado, como, e o que ainda está pendente. Um conjunto de dados que passa em algumas verificações não é, por isso, "validado"
sem ressalvas.

Analytical notice: "Índice analítico baseado em dados abertos e em limiares escolhidos pelo grupo. Não mede a qualidade do serviço nem substitui diagnóstico de campo."

## Resumo

| Área | Situação |
|---|---|
| Integridade e identidade do arquivo do IBGE | Concluído |
| Dicionário do IBGE e definição de `v0001` | Concluído |
| Consistência interna dos campos de domicílios do IBGE | Concluído |
| Total populacional municipal em relação a uma fonte externa | Parcialmente concluído; comparação com a fonte primária do IBGE pendente |
| Valores zero e regras de supressão | Apenas descritivo; regras não documentadas, nenhuma assumida |
| Validade das geometrias | Concluído; 3 geometrias inválidas, tratamento pendente |
| Hashes dos insumos do projeto | Concluído para os arquivos disponíveis; ARTESP e OSM não baixados |
| Auditoria do GTFS (SPTrans) | Concluído quanto à estrutura; questões de data de serviço e cobertura pendentes |
| Camadas do GeoSampa | Inspecionadas anteriormente; data da fonte e licença pendentes |
| Validação dos resultados (indicadores de acessibilidade) | Não iniciada |

## 1. IBGE, setores do Censo 2022

### 1.1 Download e hashes

| Item | Valor |
|---|---|
| Método | Baixado a partir do `browser_download_url` exato em `releases.json`; tamanho e SHA-256 calculados localmente |
| Resultado | HTTP 200; 90,006,177 bytes, igual ao tamanho da API; SHA-256 `80134794eed52e47650bb2fd65f19ad294eacd130b22879a2e432b5a7f35173c`, igual ao digest fornecido pela API |
| SHA-256 do GeoPackage extraído | `07affc966f82292d6f9a359adccc49e69ed55d2075936ef6d1e9c346b29a04bc` (apenas identidade local) |
| Fonte | `releases.json` (proprietária), release `data-v1` |
| Limitação | A correspondência com o digest da API verifica a transferência a partir da release, não o conteúdo em relação ao original do IBGE |

Listagem do arquivo compactado antes da extração: `SP_setores_CD2022.gpkg` (182,128,640 bytes) e `._SP_setores_CD2022.gpkg` (733 bytes, metadados do macOS, desnecessário). Sem documentação no interior.

### 1.2 Dicionário

| Item | Valor |
|---|---|
| Método | Abriu `Dicionario_de_dados_malha_agregados.xlsx` (planilhas `Setor`, `Distrito`, `Subdistrito`, `Bairro`); leu a planilha `Setor`; comparou a cópia anexada pela proprietária com a cópia em `main` (`0feb9d4`) pelo SHA-256 completo |
| Resultado | Ambas as cópias: `0dffb669ee90e1ffb86a7c8666cc066d5121d44b494013cc1149e50cc75073b1`. `V0001` = "Total de pessoas"; `V0002` total de domicílios; `V0003` domicílios particulares; `V0004` domicílios coletivos; `V0005` média de moradores em domicílios particulares ocupados; `V0006` percentual de domicílios particulares ocupados imputados; `V0007` domicílios particulares ocupados |
| Correspondência | Os campos `v0001` a `v0007` do GeoPackage existem (em minúsculas) e coincidem com os nomes do dicionário ignorando maiúsculas e minúsculas. Diferenças de nome: `CD_SUBDIS` (dicionário) vs `CD_SUBDIST`; `CD_SITUACAO` vs `CD_SIT` |
| Fonte | Arquivo do dicionário no repositório |
| Limitações | O dicionário não informa a data de referência do censo, a versão do arquivo, nem qualquer regra para valores zero ou supressão. Nota de correção: um relatório anterior comparou apenas um prefixo de 20 caracteres dos hashes; aqui os hashes completos são comparados |

### 1.3 Consistência interna (município 3550308, 27,301 setores)

| Verificação | Resultado |
|---|---|
| `v0002` = `v0003` + `v0004` | 0 violações |
| `v0007` <= `v0003` | 0 violações |
| `v0001` >= `v0007` | 0 violações |
| `CD_SETOR` único | 27,301 únicos |
| Geometria vazia ou nula; `AREA_KM2` nula ou <= 0 | 0; 0 |
| `v0001` nulo | 0 |
| Método | Consultas SQL no GeoPackage aberto somente para leitura (Python `sqlite3`) |
| Limitação | Consistência com as definições do dicionário, não exatidão em relação ao censo. `v0005` não foi recalculado porque seu numerador é o número de pessoas em domicílios particulares ocupados, não `v0001` |

### 1.4 Total populacional

| Item | Valor |
|---|---|
| Método | Soma de `v0001` no município 3550308 |
| Resultado | 11,451,999 |
| Comparação externa | O Boletim Censo Demográfico 2022 n. 01, Prefeitura de São Paulo, publicado em novembro de 2024, informa 11.451.999 residentes em 2022. Os valores são iguais |
| Limitações | Fonte secundária que cita apenas "Censo Demográfico 2022, IBGE". Não informa a versão de divulgação do IBGE nem a data de referência do censo. A página "cidades e estados" do IBGE não pôde ser aberta a partir do ambiente de revisão |
| Pendente | Comparar com a tabela primária do IBGE, identificando sua divulgação e data de referência |

### 1.5 Valores zero ("população registrada igual a zero")

| Categoria | Regra | Setores |
|---|---|---|
| A | `v0002` = 0 | 373 |
| B | `v0002` > 0, `v0003` > 0, `v0004` > 0 | 1 |
| C | `v0002` > 0, `v0003` > 0, `v0004` = 0 | 32 |
| D | `v0002` > 0, `v0003` = 0, `v0004` > 0 | 6 |
| Total | `v0001` = 0 | 412 |

Nos 412 setores `v0007` = 0. Por `CD_SIT`: 193 (1), 155 (2), 54 (8), 10 (9). Por `CD_TIPO`: 367 (4), 25 (0), 10 (1), 8 (7), 1 (2), 1 (6).
O dicionário lista `CD_SITUACAO` 9 como "Massas de água" e `CD_TIPO` 4 como "Setor com baixo patamar domiciliar".
Limitação e decisão: as fontes não dizem se um zero significa ausência de residentes, não coletado ou suprimido. Nenhum significado desse tipo é atribuído.
Os valores são preservados sem imputação. Esses setores permanecem na cobertura territorial e na auditoria e ficam fora do ranking de população afetada.

### 1.6 Geometria

| Item | Valor |
|---|---|
| Método | Shapely 2.2.0 `is_valid` nas geometrias de origem dos 27,301 setores; `explain_validity` para os motivos |
| Resultado | Todas `Polygon`. 0 vazias ou nulas. 27,298 válidas; 3 inválidas, todas "Ring Self-intersection": `355030842000772`, `355030857000168`, `355030858000491` |
| Reparo | Nenhum aplicado (`geometry_repaired` = false no relatório) |
| Pendente | Decidir o tratamento. Uma tentativa de reparo em uma cópia derivada foi autorizada uma vez, adiada e **não executada**; agora está **suspensa** e requer uma nova autorização específica. Qualquer tentativa futura ainda exige revisão e aceitação explícita do seu resultado. Enquanto isso, `src/transit_deserts` nunca repara: esses setores recebem cobertura territorial `NaN` e uma sinalização |

### 1.7 Subconjunto preparado

`src/data/prepare_ibge.py` filtra `CD_MUN` = `3550308`, mantém todas as colunas de atributos originais, reprojeta de EPSG:4674 para EPSG:31983, grava
`data/processed/ibge_sectors_sao_paulo_epsg31983.gpkg` e `data/processed/ibge_sectors_sao_paulo_report.json`, e se recusa a sobrescrever.
Releitura da saída: 27,301 linhas, EPSG:31983. Preparado e executado no ambiente de revisão (execução anterior relatada por Claude); aplicado ao repositório somente quando a proprietária adicionar os arquivos. Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária.

## 2. Auditoria do GTFS da SPTrans

| Verificação | Resultado |
|---|---|
| Método | Leu `data/raw/SPTrans/sptrans_gtfs.zip` com Python `zipfile` e `csv`; nenhuma modificação no feed |
| Arquivo | 14,315,075 bytes; SHA-256 `4c34deb6e8df4d76b36d11e20acfe3d02139d212b82dd1300d36624cec54aec2`, idêntico à cópia anexada pela proprietária (identidade local; sem checksum da fonte) |
| Tabelas | `agency`, `calendar`, `fare_attributes`, `fare_rules`, `frequencies`, `routes`, `shapes`, `stop_times`, `stops`, `trips`. Sem `feed_info.txt` |
| Paradas | 22,273; `stop_id` único; sem coordenadas ausentes; latitude -23.911109 a -23.195643, longitude -46.983953 a -46.18493; colunas `stop_id`, `stop_name`, `stop_desc`, `stop_lat`, `stop_lon` (sem `location_type`) |
| Rotas | 1,365: 1,349 de ônibus (tipo 3), 9 de metrô (1), 7 de trem (2) |
| Viagens | 2,268. Todas têm `stop_times`; todas aparecem em `frequencies`; nenhuma linha de `stop_times` se refere a uma viagem ausente |
| `stop_times` | 99,120 linhas; todas as 22,273 paradas aparecem nela |
| `frequencies` | 40,337 linhas, colunas `trip_id`, `start_time`, `end_time`, `headway_secs` (sem `exact_times`) |
| `calendar` | 6 padrões de serviço, de 2023-10-01 a 2027-06-01 |
| Interpretação | O `stop_times` pequeno é consistente com um feed baseado em frequência: uma sequência de referência por viagem, com o serviço expresso em `frequencies`. Isso substitui a preocupação anterior de que se tratasse de um extrato reduzido; não prova que o feed esteja completo |
| Limitações | Data de publicação do feed, versão e completude em relação à rede completa da SPTrans: Desconhecido nos materiais fornecidos. O GTFS é oferta programada, não operação observada. As paradas de metrô e trem por tipo de rota (109 e 104) diferem das camadas de estações do GeoSampa (94 e 109): não foram unidas por proximidade; reconciliar antes do uso |
| Pendente | Definir a janela de serviço para "atendido" (tipo de dia, faixa horária, mínimo de partidas) a partir de `calendar` e `frequencies`; verificar sobreposição com a ARTESP |

## 3. Camadas do GeoSampa

| Item | Valor |
|---|---|
| Método | Abriu os quatro GeoPackages; comparou o SHA-256 das cópias do checkout com as cópias anexadas pela proprietária |
| Resultado | Hashes iguais (listados em `assets/dataset-sources-and-downloads.md`). Todos em EPSG:31983. `distrito_municipal_v2`: 96 polígonos; `subprefeitura_v2`: 32 polígonos; `estacao_metro_v2`: 94 pontos, todos "OPERANDO"; `estacao_trem_v2`: 109 pontos, todos "OPERANDO" |
| Limitações | Data da fonte, licença e atribuição: Desconhecido nos materiais fornecidos. Validade das geometrias não testada |

## 4. Arquivos localizados, mas não baixados

| Ativo | Informado pela API | Situação |
|---|---|---|
| `artesp_gtfs.zip` (46,619,813 B) | sha256 `018af485a0de7a6e13d483b6545ed48cd23b6ce9100adfbadad2fa0e0d5b4e42` | Fornecido pela API; não verificado de forma independente. Permissão de redistribuição pendente de confirmação com a ARTESP |
| `sudeste-261108.osm.pbf` (863,293,692 B) | sha256 `15bfbd89fa16667e32fda98fa22e90e864cf31c245e9a5d79af880614d52fcdb` | Fornecido pela API; não verificado de forma independente. Carimbo de data/hora interno não verificado. Licença ODbL, atribuição "OpenStreetMap contributors" |

## 5. Itens pendentes

1. Total primário do IBGE e identificação da divulgação.
2. Tratamento das 3 geometrias inválidas.
3. Regras para zero e supressão: somente se o IBGE as documentar; nenhuma assumida.
4. Janela de serviço do GTFS, data do feed e completude; sobreposição com a ARTESP.
5. Data da fonte e licença do GeoSampa; reconciliação das estações com o GTFS.
6. Download e inspeção da ARTESP e do OSM quando necessário.
7. Validação dos próprios indicadores (não iniciada).
