# Perguntas orientadoras do professor: como o projeto responde

Espelho em inglês: [`professor-questions.md`](professor-questions.md) (original). Escrito em 2026-11-24 a partir da mensagem do professor desse dia.

**O que o projeto faz.** Mostra, para cada setor censitário do município de São Paulo, a que distância ele está de paradas de ônibus com serviço programado e quantas pessoas vivem ali. **O problema que aborda:** o baixo acesso ao transporte público programado costuma ser descrito por uma frase de distância ("a parada fica a 500 m"). Isso esconde quantas pessoas são afetadas e o que o mapa deixa de fora (declives, calçadas, travessias).

**Como as perguntas se encaixam.** O escopo aprovado é o município inteiro (análise principal). As perguntas do professor falam de "um bairro", então são respondidas como um **estudo de caso dentro da análise municipal**, em uma *ficha do território*. A decisão de escopo não é reaberta.

## Selos de estado usados em todo lugar (slides, HTML, README)

| Selo | Significado |
|---|---|
| **Verificado** | Conferido nos dados ou no código do próprio projeto, com o local indicado |
| **Estimado (cenário)** | Calculado sob um parâmetro que é *proposta*, ainda não aprovado; nunca é resultado |
| **Pesquisa externa, a confirmar** | Encontrado na web; fonte e data indicadas; ainda não confirmado com o órgão primário |
| **Pendente** | Não feito; a entrada que falta é nomeada |

## Áreas do estudo de caso (proposta, ainda não confirmada)

| Papel | Área | Por que proposta | A conferir nos dados |
|---|---|---|---|
| Principal | **Grajaú** | Periférica; existe estação da CPTM na Linha 9-Esmeralda (as perguntas 3 e 5 se aplicam) | População, número de paradas programadas, coincidência de `NM_BAIRRO` / `NM_DIST` |
| Contraste | **Parelheiros** | Periférica; sem estação de trem (a extensão da Linha 9 está só em estudo, ver pergunta 6); combina com o exemplo de ônibus alimentador da pergunta 7 | Idem |

A escolha final deve vir de critérios escritos e conferidos nos dados (população, escassez de paradas programadas, presença de trem, disponibilidade de dados). **Nenhum critério tem limiar aprovado.** A autora confirma as áreas.

## As sete perguntas

| # | Pergunta | Resposta agora | Estado | O que falta |
|---|---|---|---|---|
| 1 | Por que o bairro foi escolhido? | Critérios e áreas propostos acima | **Pendente** (confirmação da autora) | Critérios calculados nos dados; decisão da autora |
| 2 | População do bairro | Definida como a soma de `v0001` ("Total de pessoas") dos setores dentro da área. Total do município, para contexto: 11.451.999 (execução anterior relatada pelo Claude, não reproduzida no Mac da autora) | **Pendente** | A camada de setores tem as colunas `NM_BAIRRO` e `NM_DIST` (listadas no registro de inspeção de 2026-11-19 em `assets/dataset-sources-and-downloads.pt-BR.md`), então um vínculo pode existir. **Desconhecido nos materiais fornecidos:** se estão preenchidas para todos os setores da área e se Grajaú e Parelheiros aparecem como `NM_BAIRRO` ou só como valores de `NM_DIST` (até onde sei, ambos são distritos municipais: a confirmar nos dados). Por que importa: a unidade da soma (bairro ou distrito) muda a população. Hipótese que não deve ser assumida: que o bairro do IBGE seja igual ao limite de distrito da Prefeitura. Evidência necessária: os valores distintos de `NM_BAIRRO` e `NM_DIST` na camada preparada |
| 3 | Quando o metrô/trem chegou? | **Grajaú:** a estação atual da Linha 9-Esmeralda foi reconstruída e reaberta em 21 de abril de 2008; existiu antes uma estação da FEPASA (ano de abertura dado como 1992 e como 26/09/1996 na mesma fonte), desativada em dezembro de 2001. **Parelheiros:** nenhuma estação de trem encontrada | **Pesquisa externa, a confirmar** | Confirmar com CPTM ou Metrô. Fonte: [Wikipedia, Grajaú (CPTM)](https://en.wikipedia.org/wiki/Graja%C3%BA_(CPTM)), fonte secundária que se contradiz no primeiro ano de abertura |
| 4 | Ferramentas e bibliotecas | Python 3.12; pandas, numpy, geopandas, pyogrio, shapely (≥ 2), scipy, pyyaml; MapLibre GL JS 5.6.0 (mapa interativo offline, BSD-3-Clause, embutido); pytest e ruff; GitHub Actions; JupyterLab para notebooks | **Verificado** (em `requirements*.txt`, `vendor/`, `.github/workflows/`) | O código está escrito, mas ainda não foi executado de ponta a ponta |
| 5 | Tempo do ponto mais distante até Sé, Pinheiros e Barra Funda | **Não respondida como pedida.** O método mede distância em linha reta até a parada mais próxima, não uma viagem. Um *benchmark de referência* pode dar a distância em linha reta do ponto mais distante do setor até a parada mais próxima e até as três estações; minutos só como distância ÷ velocidade sob uma velocidade proposta (4,8 km/h, com 3,6 e 5,4 como sensibilidade) | **Pendente** (velocidade não aprovada) | Aprovação da velocidade pela autora; definição de "ponto mais distante"; coordenadas das estações (camada do GeoSampa, data e licença pendentes). Tempo real de viagem exige roteamento de transporte público sobre o GTFS, que não está implementado |
| 6 | Há previsão de melhora? | **Parelheiros:** em 13/04/2026 o governador disse que a concessionária concluía estudos para estender a Linha 9-Esmeralda de Varginha em direção a Parelheiros. A reportagem não traz aprovação, data nem custo, e não há certeza de ligação com ônibus ([Diário do Transporte](https://diariodotransporte.com.br/2026/04/13/motiva-esta-concluindo-os-estudos-para-levar-a-linha-9-esmeralda-para-parelheiros-diz-tarcisio/)). **Grajaú:** ainda não pesquisado | **Pesquisa externa, a confirmar** (Parelheiros); **Pendente** (Grajaú) | Documentos primários (CPTM, planos estadual e municipal) |
| 7 | Solução proposta | Duas **hipóteses**, não resultados: (a) estender uma linha de trem que já chega a um bairro próximo; (b) uma linha de ônibus ou micro-ônibus da área até a estação de trem mais próxima. O método poderia testá-las recalculando os resultados A e B com paradas hipotéticas | **Pendente**: só hipóteses, efeito desconhecido | O cenário de paradas hipotéticas **não está implementado** no pacote; exige autorização da autora e parâmetros aprovados |

## O que pode e o que não pode ser dito

- **Pode dizer:** quais perguntas o projeto responde, quais estão pendentes e por quê.
- **Não pode dizer:** que alguma área é "a pior", que uma proposta funcionaria, ou que o benchmark é tempo real de viagem.
- Fontes da web são pistas de pesquisa. Confirme com o órgão primário antes de ir para o relatório final.

> Resultado analítico baseado em dados abertos e em parâmetros aprovados pela autora. Não mede a qualidade do serviço nem substitui diagnóstico de campo.
