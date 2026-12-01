# Mapeamento CRISP-DM

Espelho em inglês: [`crisp-dm.md`](crisp-dm.md) (original). Em que ponto está cada fase do CRISP-DM. "Feito" significa que o artefato existe, não que foi validado.

| Fase | O que existe | Estado | Em aberto |
|---|---|---|---|
| 1. Entendimento do negócio | Resumo do briefing (PDF), metodologia, nota de produto | Feito para a primeira versão | Confirmar com o professor as exigências não verificadas |
| 2. Entendimento dos dados | Auditoria do IBGE e do GTFS, inspeção do GeoSampa, `docs/data-validation.md` | Feito no ambiente de revisão do Claude; **não reproduzido no Mac** | Total primário do IBGE; data e completude do GTFS; licença do GeoSampa |
| 3. Preparação dos dados | `src/data/prepare_ibge.py`; código de validação e GTFS em `src/transit_deserts/` | Script executado no ambiente de revisão; pacote **não executado** | Reparo de geometria suspenso; janela de serviço pendente |
| 4. Modelagem | Métricas baseadas em regras (A, B) e dois rankings. Nenhum modelo de aprendizado de máquina | Código escrito, não executado | Limiar, regra de fronteira, hipótese, desempates pendentes |
| 5. Avaliação | Testes sintéticos (escritos), verificações com dados reais (escritas, puladas se ausentes), sensibilidade exploratória | **Não executados** | Executar no Mac e revisar à mão; a validação dos indicadores em si não começou |
| 6. Implantação | Visualizador FabiWay (repositório separado), mapa offline, apresentação HTML, workflow de CI | Escritos; não abertos em navegador pelo autor do pacote | Nada está publicado |

Observação: o README anterior prometia um "benchmark de modelos com validação cruzada espacial". Este pacote não contém tal modelo; se a disciplina exigir um, é um item de trabalho separado e ainda indefinido (veja `docs/governance.pt-BR.md`, seção 2).
