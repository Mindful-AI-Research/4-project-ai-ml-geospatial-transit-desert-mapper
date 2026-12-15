# Semântica dos dados

Espelho em inglês: [`data-semantics.md`](data-semantics.md) (original). O que cada campo e coluna de saída significa, e o que **não** deve ser lido nele.

## Campos de entrada (camada de setores do IBGE, EPSG:31983 após o preparo)

| Campo | Significado (fonte: dicionário do IBGE, aba `Setor`, conforme registrado em `docs/data-validation.md`) | Não ler como |
|---|---|---|
| `CD_SETOR` | Identificador do setor, único | um bairro |
| `CD_MUN` | Código do município; `3550308` = São Paulo | |
| `v0001` | "Total de pessoas" | moradores em determinada hora; medida de demanda |
| `v0002`, `v0003`, `v0004` | Contagens de domicílios: total, particulares, coletivos | pessoas |
| `CD_SIT` / `SITUACAO`, `CD_TIPO` | Situação e tipo do setor (urbano/rural e outros) | nota de qualidade |

Um zero em `v0001` é rotulado **"população registrada igual a zero"**. As fontes não dizem se significa ausência de moradores, não coleta ou supressão, então nenhum sentido é presumido. Um valor **ausente** é outro estado e nunca vira zero.

## Categorias de zeros (somente auditoria)

| Cat. | Regra sobre setores com zero | Contagem registrada |
|---|---|---|
| A | `v0002` = 0 | 373 |
| B | `v0002` > 0, `v0003` > 0, `v0004` > 0 | 1 |
| C | `v0002` > 0, `v0003` > 0, `v0004` = 0 | 32 |
| D | `v0002` > 0, `v0003` = 0, `v0004` > 0 | 6 |

As letras A a D classificam zeros e não têm relação com os resultados A e B abaixo. Um setor com zero que não se encaixe em nenhuma regra seria reportado como `unclassified`.

## Colunas de saída (`sector_metrics`)

| Coluna | Significado | Limite |
|---|---|---|
| `population_status` | `positive`, `registered_zero` ou `missing` | |
| `area_m2` | Área do setor em EPSG:31983 | |
| `representative_point_ok` | Um ponto representativo foi obtido | |
| `dist_nearest_eligible_stop_m` | Distância em linha reta, em metros, do ponto representativo até a parada elegível mais próxima; `inf` se não houver | Não é rota a pé; não é minutos |
| `served_representative_point` | Resultado A: `true`, `false` ou `undetermined` (ponto ou distância indisponível) | Depende do limiar aprovado e da regra de fronteira |
| `n_eligible_stops_radius` | Paradas elegíveis dentro do raio aprovado | |
| `departures_unique_radius` | Partidas na janela nessas paradas, cada viagem (run) do GTFS contada uma vez | Oferta programada, não operação observada |
| `coverage_fraction` | Resultado B: parcela da área do setor dentro da união dos buffers das paradas, de 0 a 1 | `NaN` quando a geometria é inválida (não reparada) |
| `geometry_valid_for_coverage` | Se B pôde ser calculado | |

Uma **parada elegível** é uma parada com pelo menos o número aprovado de partidas na janela de serviço aprovada. A janela, a contagem e o raio são parâmetros pendentes.

## Rankings

`ranking_accessibility`: setores com `v0001 > 0`, ordenados pela maior distância, com empates resolvidos pelos desempates aprovados; empates no corte são informados. `ranking_people_affected`: `estimated_people_unserved = v0001 × (1 − coverage_fraction)`, **somente** sob a hipótese de distribuição uniforme aprovada; estimativa agregada, nunca contagem exata. Não há pontuação combinada.

## Colunas de tempo

Nenhuma. Minutos exigem velocidade de caminhada aprovada: "Conversão em minutos não realizada: velocidade de caminhada (decidida em 06/12/2026; ver walking-speed.pt-BR.md) pendente de aprovação."
