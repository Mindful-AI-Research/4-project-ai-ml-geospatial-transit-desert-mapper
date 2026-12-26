# São Paulo Transit Desert Mapper — Fontes e downloads dos datasets

Espelho em inglês: [`dataset-sources-and-downloads.md`](dataset-sources-and-downloads.md) (original).

## Visão geral

Este documento cataloga os datasets utilizados pelo São Paulo Transit
Desert Mapper e explica onde obtê-los e onde armazená-los localmente.

Repositório do projeto:
https://github.com/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper

Releases dos datasets:
https://github.com/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases

Datasets grandes são distribuídos por meio de GitHub Releases ou de suas
fontes oficiais, em vez de armazenados na árvore de código-fonte do Git.

Clonar o repositório não baixa automaticamente os assets das releases.

Este documento é um catálogo de downloads, não uma evidência de que um dataset
tenha sido baixado, inspecionado ou validado.

## Catálogo de datasets

Verificações detalhadas: `docs/data-validation.pt-BR.md`. Rótulos de status: **Localizado** (Located), **Baixado** (Downloaded), **Inspecionado** (Inspected), **Validado** (Validated) (ver "Status de validação"). Os valores de hash são rotulados pela origem. Última atualização: 2026-11-19.

| Dataset | Uso pretendido | Tag da release | Arquivo exato | Link de download (do `browser_download_url` da API) | Tamanho informado pela API (bytes) | SHA-256 | Caminho local esperado | Status de verificação |
|---|---|---|---|---|---|---|---|---|
| IBGE, Censo 2022 | Limites e atributos dos setores censitários; variável de população `v0001` = "Total de pessoas" conforme o dicionário | `data-v1` | `SP_setores_CD2022.tar.gz` | https://github.com/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases/download/data-v1/SP_setores_CD2022.tar.gz | 90,006,177 | `80134794eed52e47650bb2fd65f19ad294eacd130b22879a2e432b5a7f35173c` (fornecido pela API; confirmado de forma independente em 2026-11-19 contra uma cópia baixada localmente) | Arquivo compactado: `data/raw/IBGE/SP_setores_CD2022.tar.gz`; caminho de leitura: `data/raw/IBGE/SP_setores_CD2022.gpkg` | Baixado e inspecionado (ver "Registro de inspeção do IBGE"). Não validado. Dicionário localizado (`Dicionario_de_dados_malha_agregados.xlsx`) |
| ARTESP, GTFS | Serviços metropolitanos de ônibus próximos à divisa do município, sujeitos à inspeção de cobertura | `data-artesp-2026-11-09` | `artesp_gtfs.zip` | https://github.com/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases/download/data-artesp-2026-11-09/artesp_gtfs.zip | 46,619,813 | `018af485a0de7a6e13d483b6545ed48cd23b6ce9100adfbadad2fa0e0d5b4e42` (fornecido pela API; não verificado de forma independente) | `data/raw/artesp/artesp_gtfs.zip` | Localizado. Não baixado nem inspecionado. Permissão de redistribuição pendente de confirmação com o provedor |
| OpenStreetMap / Geofabrik | Dados viários para validação de acesso a pé | `data-osm-sudeste-2026-11-08` | `sudeste-261108.osm.pbf` | https://github.com/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases/download/data-osm-sudeste-2026-11-08/sudeste-261108.osm.pbf | 863,293,692 | `15bfbd89fa16667e32fda98fa22e90e864cf31c245e9a5d79af880614d52fcdb` (fornecido pela API; não verificado de forma independente) | `data/raw/osm/sudeste-261108.osm.pbf` | Localizado. Não baixado nem inspecionado. Carimbo de data/hora interno não verificado |
| SPTrans, GTFS | Pontos de ônibus municipais, linhas, viagens, serviço programado | Nenhuma encontrada no JSON de Releases | `sptrans_gtfs.zip` (no checkout do repositório, commit `c8ef414`) | Não aplicável (o arquivo está na árvore do Git) | 14,315,075 (tamanho do arquivo, medido) | `4c34deb6e8df4d76b36d11e20acfe3d02139d212b82dd1300d36624cec54aec2` (calculado localmente; idêntico à cópia anexada pelo proprietário; sem checksum de origem para comparar) | `data/raw/SPTrans/sptrans_gtfs.zip` | Localizado e inspecionado (ver `docs/data-validation.pt-BR.md`, seção GTFS). Data de publicação do feed: Desconhecido nos materiais fornecidos (sem `feed_info.txt`) |
| GeoSampa | Limites de distritos e subprefeituras, estações de metrô e de trem | Nenhuma encontrada no JSON de Releases | `distrito_municipal_v2.gpkg` (2,408,448 B), `subprefeitura_v2.gpkg` (1,495,040 B), `estacao_metro_v2.gpkg` (139,264 B), `estacao_trem_v2.gpkg` (143,360 B), todos no checkout | Não aplicável (os arquivos estão na árvore do Git) | Conforme listado (medido) | Calculados localmente, idênticos às cópias anexadas pelo proprietário: `cc59fd63fb4f4f106cc8782491b1020f3fe781d82091b2f9f6c6c531cbdd16a2`, `71bde555e877bb4f454baf54710a2d5a764aa9a251ad47e7351149cc235a5191`, `c55327710933a9a20d3bf343c63864e6742a030a3e63c187d31711c9a085db34`, `1a3ff5d150489ccd713f623f4f5e072af7db3f73c4f65ccad2cbf77d131568a8` | `data/raw/geosampa/` | Localizado e inspecionado (ver `docs/data-validation.pt-BR.md`). Data da fonte e licença: Desconhecido nos materiais fornecidos |

Duas afirmações diferentes são registradas para SPTrans e GeoSampa e não devem ser confundidas:
1. O `releases.json` fornecido em 2026-11-19 lista apenas três releases; nenhuma corresponde a SPTrans ou GeoSampa.
2. Os arquivos existem no checkout do repositório (commit `c8ef414`). Seus valores SHA-256 são iguais aos das cópias inspecionadas anteriormente, portanto aquela inspeção se aplica a eles. Trata-se de uma verificação de identidade, não de prova de correção em relação à fonte original.

Os três valores SHA-256 de ARTESP e OSM são "fornecidos pela API; não verificados de forma independente" até serem comparados com um arquivo baixado. O valor do IBGE foi comparado em 2026-11-19 e conferiu.

“Verificação pendente” significa que a informação relevante não
foi confirmada para este catálogo. Não significa que o dataset
esteja indisponível.

## Documentação específica de cada dataset

Consulte o README correspondente, se existir no repositório:

| Dataset | Local da documentação |
|---|---|
| IBGE | `data/raw/IBGE/README.pt-BR.md` |
| SPTrans | `data/raw/SPTrans/README.md` |
| ARTESP | `data/raw/artesp/README.md` |
| OpenStreetMap | `data/raw/osm/README.md` |
| GeoSampa | `data/raw/geosampa/README.md` |

Esses caminhos são relativos à raiz do repositório.

Ao adicionar links clicáveis a partir deste documento, use caminhos relativos
a `assets/`. Por exemplo, um README do IBGE verificado seria vinculado como
`../data/raw/IBGE/README.pt-BR.md`.

## Como encontrar os assets das releases

### Usando o site do GitHub

1. Abra a página de Releases do projeto.
2. Selecione a release correspondente ao dataset necessário.
3. Expanda a seção Assets.
4. Localize o dataset pelo nome de arquivo verificado.
5. Baixe o arquivo e coloque-o no diretório local esperado.

Não confunda os arquivos ZIP ou TAR.GZ de código-fonte gerados
automaticamente com os assets dos datasets.

Registre a tag da release e o nome exato do asset utilizado.

### Usando a API do GitHub

Se a página de Releases for de difícil acesso, inspecione a API pública
de Releases:

https://api.github.com/repos/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases

Os campos relevantes incluem:

- `tag_name`: tag da release.
- `assets[].name`: nome de arquivo do asset.
- `assets[].size`: tamanho do asset em bytes.
- `assets[].browser_download_url`: URL de download direto.

Exemplo de requisição para um ambiente com acesso à rede:

```bash
curl -fL \
  [https://api.github.com/repos/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases](https://api.github.com/repos/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases)
```

Use as URLs de download retornadas. Não construa links de download
a partir de tags ou nomes de arquivo não verificados.

Uma requisição malsucedida não estabelece que um asset esteja ausente.
Verifique a resposta HTTP, os requisitos de autenticação e as restrições
de rede do ambiente antes de tirar conclusões.

Nunca faça commit de credenciais ou tokens de acesso no repositório.

## Organização local

```text
data/
├── raw/
│   ├── IBGE/
│   ├── SPTrans/
│   ├── artesp/
│   ├── geosampa/
│   └── osm/
└── processed/
```

Preserve a capitalização das pastas. Em particular, `IBGE` e `SPTrans`
não devem ser substituídos silenciosamente por alternativas em minúsculas.

O diretório `assets/` contém este catálogo. Ele não é o local de
armazenamento pretendido para os datasets brutos.

## Aquisição e extração

1. Leia a documentação específica do dataset.
2. Verifique a fonte ou a release e o nome exato do arquivo.
3. Confira o tamanho do download antes de transferir arquivos grandes.
4. Baixe o arquivo original para o diretório de dados brutos esperado.
5. Preserve o download original sem alterações.
6. Inspecione os arquivos compactados antes da extração.
7. Extraia cópias de trabalho para um subdiretório separado quando necessário.
8. Configure o pipeline para usar o caminho de entrada real.
9. Salve as saídas limpas, filtradas ou transformadas em
   `data/processed/`.

Não presuma que um arquivo compactado contém um nome de arquivo ou camada específico.
Evite manter downloads duplicados, a menos que seja necessário e documentado.

Não adicione datasets brutos grandes ao histórico do Git.

## Notas sobre os datasets

### IBGE — Censo 2022

Layout aprovado: manter o arquivo compactado original sem alterações em
`data/raw/IBGE/SP_setores_CD2022.tar.gz`. Extrair apenas o GeoPackage para
`data/raw/IBGE/SP_setores_CD2022.gpkg` sem sobrescrever um arquivo existente:

```bash
tar -xzk -f data/raw/IBGE/SP_setores_CD2022.tar.gz -C data/raw/IBGE SP_setores_CD2022.gpkg
```

O arquivo compactado também contém um arquivo de metadados do macOS (`._SP_setores_CD2022.gpkg`); ele não é necessário.

Produto (a partir do link do README e dos metadados de download do arquivo): IBGE, Censo 2022,
"Agregados por Setores Censitários", "malha com atributos", estado de São Paulo.
Versão exata do produto ou data de publicação: Desconhecido nos materiais fornecidos.

Mantenha os dados de origem do estado inteiro sem alterações e salve o subconjunto municipal de São Paulo como saída derivada.
Não substitua automaticamente valores de população ausentes por zero.

**Dicionário de variáveis.** `data/raw/IBGE/Dicionario_de_dados_malha_agregados.xlsx` está presente na branch `main`
(commit `0feb9d4`, idêntico byte a byte à cópia fornecida pelo proprietário, verificado por prefixo de SHA-256). A planilha `Setor`
define `V0001` como "Total de pessoas" e `V0002` a `V0007` como contagens e percentuais de domicílios (ver
`data/raw/IBGE/README.pt-BR.md`). O dicionário não documenta como zeros ou supressões são tratados.

#### Registro de inspeção do IBGE (2026-11-19)

Realizada em uma cópia baixada do link exato da API; o arquivo compactado foi listado antes da extração.

| Verificação | Resultado |
|---|---|
| Download | HTTP 200; tamanho 90,006,177 bytes, igual ao valor da API; SHA-256 local igual ao valor fornecido pela API |
| Conteúdo do arquivo compactado | Duas entradas: `SP_setores_CD2022.gpkg` (182,128,640 bytes) e um arquivo de metadados do macOS `._SP_setores_CD2022.gpkg` (733 bytes). Nenhuma documentação, dicionário ou README dentro |
| Indício de proveniência | Os metadados do macOS registram a URL de origem como a pasta FTP do IBGE no link do README. Apenas um indício; não é uma declaração oficial |
| Camadas do GeoPackage | Uma camada de feições, `SP_setores_CD2022`, polígonos, SRS id 4674 (coordenadas geográficas; reprojetar para EPSG:31983 antes de trabalho métrico) |
| Descrições de campos no arquivo | Nenhuma encontrada: sem tabelas `gpkg_metadata` e sem `gpkg_data_columns` |
| Linhas | 103,620 setores no estado; 27,301 com `CD_MUN` = `3550308` (`NM_MUN` = São Paulo) |
| Colunas (38) | `CD_SETOR`, `SITUACAO`, `CD_SIT`, `CD_TIPO`, `AREA_KM2`, região, estado, município (`CD_MUN`, `NM_MUN`), distrito (`CD_DIST`, `NM_DIST`), subdistrito, `NM_BAIRRO`, núcleo urbano e outros códigos e nomes territoriais, e `v0001` a `v0007` |
| `v0001` a `v0007`, município 3550308 | Sem nulos em nenhuma das sete. `v0001`: mín. 0, máx. 2221, soma 11,451,999; 412 setores têm `v0001` = 0. As demais colunas têm intervalos diferentes. Estas são estatísticas descritivas, não definições |
| `SITUACAO` | 10 setores com `SITUACAO` vazia (`CD_SIT` = 9), 254 "Rural" e 27,037 "Urbana". Os códigos `CD_SIT` e `CD_TIPO` não são decodificados aqui |

Não realizado neste registro: validade das geometrias e comparação com um total externo; ver "Verificações adicionais" abaixo. Definições das variáveis: ver as verificações de correspondência com o dicionário abaixo.
Nota para a metodologia: `v0001` tem zeros, mas não tem nulos no município, e o dicionário não documenta regras de zero ou
supressão. A soma de `v0001` para o município (11,451,999) não é comparada aqui com um total oficial.

#### Verificações de correspondência com o dicionário do IBGE (2026-11-19, município 3550308, 27,301 setores)

| Verificação | Resultado |
|---|---|
| Definição de `V0001` na planilha `Setor` | "Total de pessoas" |
| Campo do GeoPackage | `v0001` existe (INTEGER), correspondido pelo nome ignorando maiúsculas e minúsculas |
| `v0002` = `v0003` + `v0004` (total = domicílios particulares + coletivos) | 0 violações |
| `v0007` <= `v0003` (ocupados <= domicílios particulares) | 0 violações |
| `v0001` >= `v0007` (pessoas >= domicílios particulares ocupados) | 0 violações |
| `CD_SETOR` único; geometria vazia; `AREA_KM2` nula ou <= 0 | 27,301 únicos; 0; 0 |

Estas verificações mostram que os dados são internamente consistentes com o dicionário. Elas não validam as contagens
em relação aos totais externos do IBGE. `v0005` não foi verificado contra `v0001 / v0007` porque sua definição usa pessoas
em domicílios particulares ocupados, não `v0001`.

População registrada igual a zero ("população registrada igual a zero"): 412 setores com `v0001` = 0. Categorias mutuamente
exclusivas, por campos de domicílios (`v0002` total, `v0003` particulares, `v0004` coletivos):

| Categoria | Regra | Setores |
|---|---|---|
| A | `v0002` = 0 (nenhum domicílio de qualquer tipo) | 373 |
| B | `v0002` > 0, `v0003` > 0 e `v0004` > 0 | 1 |
| C | `v0002` > 0, `v0003` > 0, `v0004` = 0 (apenas domicílios particulares) | 32 |
| D | `v0002` > 0, `v0003` = 0, `v0004` > 0 (apenas domicílios coletivos) | 6 |
| Total | | 412 |

Correção: a afirmação anterior "33 têm `v0001` = 0 mas `v0003` > 0" estava correta (B + C), mas omitia os seis setores da
categoria D, que têm apenas domicílios coletivos (`v0004` > 0, `v0003` = 0). Em todos os 412 setores `v0007` = 0.
Por `CD_SIT`: 193 (código 1), 155 (código 2), 54 (código 8), 10 (código 9). Por `CD_TIPO`: 367 tipo 4, 25 tipo 0, 10 tipo 1, 8 tipo 7,
1 tipo 2, 1 tipo 6. O dicionário lista `CD_SITUACAO` 9 como "Massas de água" e `CD_TIPO` 4 como "Setor com baixo patamar domiciliar".
Se um zero significa ausência de moradores, não coletado ou suprimido NÃO está documentado: nenhum significado desse tipo é atribuído.

#### Verificações adicionais (2026-11-20)

| Item | Resultado |
|---|---|
| Cópias do dicionário | SHA-256 completo comparado: o anexo e a cópia de `main` (`0feb9d4`) são ambos `0dffb669ee90e1ffb86a7c8666cc066d5121d44b494013cc1149e50cc75073b1`. Correção: o relatório anterior comparou apenas um prefixo de 20 caracteres; os hashes completos agora são comparados e iguais |
| Soma municipal de `v0001` | 11,451,999. Uma fonte secundária, o boletim municipal de saúde "Boletim Censo Demográfico 2022 n. 01" (Prefeitura de São Paulo, publicado em novembro de 2024), informa 11.451.999 residentes para o município em 2022 e cita apenas "Censo Demográfico 2022, IBGE". Valores iguais. Limites: esta não é uma página primária do IBGE (a página "cidades e estados" do IBGE não pôde ser aberta a partir deste ambiente); nem a versão de divulgação do IBGE nem a data de referência do censo são indicadas nessa fonte. Uma comparação com a tabela primária do IBGE, identificando sua divulgação e data, ainda está pendente |
| Geometria | Não vazias: 27,301 de 27,301 (0 vazias ou nulas). A validade foi testada com Shapely `is_valid` nas geometrias de origem: 27,298 válidas e 3 inválidas, todas "Ring Self-intersection" (setores `355030842000772`, `355030857000168`, `355030858000491`). Nenhum reparo foi aplicado. Todas as geometrias são `Polygon` |

#### Subconjunto preparado (preparado e executado no ambiente de revisão; reprodução local no Mac pendente; versionado apenas se o proprietário fizer o commit)

O script `src/data/prepare_ibge.py` filtra `CD_MUN` = `3550308` (27,301 setores), mantém as 36 colunas de atributos originais e a geometria,
reprojeta de EPSG:4674 para EPSG:31983 e grava `data/processed/ibge_sectors_sao_paulo_epsg31983.gpkg` e
`data/processed/ibge_sectors_sao_paulo_report.json`. Ele se recusa a sobrescrever saídas existentes e nunca modifica a entrada. A coluna `id` do
GeoPackage de origem é um id de feição e é regenerada pelo gravador. SHA-256 do arquivo de entrada (GeoPackage extraído):
`07affc966f82292d6f9a359adccc49e69ed55d2075936ef6d1e9c346b29a04bc`. A saída foi relida: 27,301 linhas, EPSG:31983.

### SPTrans — GTFS

Confirme a conclusão do download e inspecione o feed antes da análise.

Verifique as datas do feed, os calendários de serviço, as coordenadas dos pontos, os identificadores
e as relações entre pontos, linhas, viagens e horários de parada.

Não trate um registro de serviço programado como prova de operação observada.

### ARTESP — GTFS

Um nome de arquivo discutido durante a aquisição foi `artesp_gtfs.zip`.
Confirme o nome real do asset da release antes de usá-lo.

Inspecione a cobertura geográfica, as datas de serviço, as tabelas obrigatórias,
os registros ausentes e a sobreposição com outros datasets de transporte.

Não presuma que todos os serviços do feed sejam relevantes para o
município de São Paulo.

### OpenStreetMap / Geofabrik

O nome de arquivo discutido durante a aquisição foi:

`sudeste-261108.osm.pbf`

Caminho local esperado, se esse nome de arquivo for confirmado:

`data/raw/osm/sudeste-261108.osm.pbf`

O extrato pretendido cobre o Sudeste do Brasil. Confirme sua cobertura
e metadados reais antes do processamento.

Preserve o arquivo PBF original e crie extratos da área de estudo
como saídas derivadas.

Inspecione as restrições de acesso de pedestres e a conectividade da rede
antes de usar a rede para cálculos de distância a pé.

Não descreva a distância em linha reta como distância pela rede viária.

### GeoSampa

O fluxo de aquisição identificou arquivos GeoPackage para:

- Distritos.
- Subprefeituras.
- Estações de metrô.
- Estações de trem.

Confirme os nomes exatos dos arquivos, os nomes das camadas, as datas das fontes, os sistemas
de referência de coordenadas e os atributos relevantes.

Documente qualquer sobreposição entre as camadas de estações e os pontos do GTFS
antes de combiná-los.

## Registro de proveniência

Para cada insumo, registre:

| Campo | Informação necessária |
|---|---|
| Dataset | Nome do dataset e do produto |
| Publisher | Provedor original dos dados |
| Source URL | Fonte oficial verificada |
| Release | URL e tag verificadas da release do projeto, se aplicável |
| Asset | Nome de arquivo e URL exatos do arquivo baixado |
| Reference period | Ano do censo, data do snapshot ou período de serviço |
| Download date | Data real da aquisição |
| File size | Tamanho do arquivo baixado |
| Checksum | SHA-256, quando calculado |
| License | Termos específicos do dataset e atribuição |
| Inspection | Camadas, tabelas, esquema e cobertura verificados |
| Validation | Verificações realizadas, resultados e problemas não resolvidos |

Não infira a data de download a partir da data de referência do dataset ou
do nome do arquivo.

Um checksum calculado localmente registra a identidade daquele arquivo
local. Ele verifica uma transferência em relação à fonte apenas quando comparado
com um checksum de fonte confiável.

## Status de validação

Use descrições de status explícitas:

- **Localizado (Located):** uma fonte ou link de download foi identificado.
- **Baixado (Downloaded):** o arquivo está disponível no ambiente de trabalho.
- **Inspecionado (Inspected):** sua estrutura e metadados foram examinados.
- **Validado (Validated):** verificações documentadas foram realizadas e seus
  resultados registrados.

Um dataset pode passar em algumas verificações e ainda ter problemas não resolvidos.
Registre as limitações em vez de atribuir um rótulo incondicional de
“validado”.

## Limitações temporais e metodológicas

Os dados de população referem-se ao Censo 2022, enquanto os feeds de transporte e
os extratos da rede viária podem referir-se a períodos posteriores.

Registre essas diferenças e explique como elas afetam a interpretação.

Este catálogo não define:

- Limiares de acessibilidade.
- Velocidades de caminhada.
- Pesos dos indicadores.
- Regras de classificação de desertos.
- Critérios de ranqueamento.

Documente e justifique essas decisões na metodologia.

Não apresente um tempo de caminhada presumido, derivado da distância em linha reta,
como um tempo de deslocamento observado ou uma estimativa de caminhada roteirizada.

## Licenciamento e atribuição

Cada dataset permanece sujeito à sua própria licença e aos seus termos de uso.

A licença de software do repositório não substitui as licenças de datasets
de terceiros.

Verifique e preserve os requisitos de atribuição para IBGE, SPTrans,
ARTESP, GeoSampa, OpenStreetMap, Geofabrik e quaisquer fontes adicionais
efetivamente utilizadas.

Não presuma que a redistribuição é permitida apenas porque um arquivo
pode ser baixado publicamente.

## Manutenção

Atualize este catálogo sempre que:

- Um snapshot de dataset mudar.
- Um asset for adicionado, substituído ou removido.
- Um caminho local mudar.
- Um link de download direto for verificado.
- Novos resultados de validação ficarem disponíveis.

Mantenha o README principal, os READMEs específicos de cada dataset, a configuração do pipeline
e a apresentação consistentes com este documento.
