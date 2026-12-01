# 02 · GTFS and access metrics

**Notebook:** `notebooks/02_gtfs_and_access_metrics.ipynb`
**Result:** all eight method parameters are `pending`; the stage printed `BLOCKED`; no metrics were computed.
**Needs to proceed:** approval of `served_threshold_m`, `distance_boundary`, `service_window` and `frequency_role` in `config/parameters.yaml`.

## Speaker notes (oral presentation)

- "This notebook measures how well each area is served by public transport. But it only works if the rules of the method are approved."
- "A parameter is a rule, like how far a person is willing to walk. Today all of them are still pending."
- "So the program stopped and said BLOCKED. That is not a failure. It is a safety lock."
- "We did not invent any numbers to make it run. The lock stays closed until the author approves the rules."
- "Distance in a straight line is not the same as a walking route, so we do not call it minutes yet."

## Terms

- **GTFS:** a standard format for public transport data, such as stops and timetables.
- **Parameter:** a rule or number the method needs, like a walking distance.
- **Pending:** not yet approved.
- **Radial distance:** the straight-line distance between two points.

---

# 02 · GTFS e métricas de acesso

**Notebook:** `notebooks/02_gtfs_and_access_metrics.ipynb`
**Resultado:** os oito parâmetros do método estão `pending`; a etapa imprimiu `BLOCKED`; nenhuma métrica foi calculada.
**Para continuar:** aprovação de `served_threshold_m`, `distance_boundary`, `service_window` e `frequency_role` em `config/parameters.yaml`.

## Falas para a apresentação oral

- "Este notebook mede o quanto cada área é atendida pelo transporte público. Mas ele só funciona se as regras do método estiverem aprovadas."
- "Um parâmetro é uma regra, como a distância que uma pessoa aceita caminhar. Hoje todas ainda estão pendentes."
- "Então o programa parou e disse BLOCKED. Isso não é falha. É uma trava de segurança."
- "Não inventamos nenhum número para fazê-lo rodar. A trava continua fechada até a autora aprovar as regras."
- "Distância em linha reta não é o mesmo que um trajeto a pé, então ainda não chamamos de minutos."

## Termos

- **GTFS:** um formato padrão para dados de transporte público, como paradas e horários.
- **Parâmetro:** uma regra ou um número de que o método precisa, como uma distância de caminhada.
- **Pending:** ainda não aprovado.
- **Distância radial:** a distância em linha reta entre dois pontos.
