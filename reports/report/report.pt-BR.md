---
title: "São Paulo Transit Desert Mapper (FabiWay): relatório técnico"
subtitle: "Situação em 2026-11-24. Versão em inglês: report.md"
---

**Autora:** Fabiana Campanari · **Professor:** Giovani Giulio Tristão Thibes Vieira · PUC-SP, FACEI, Bacharelado em IA Centrada no Humano e Ciência de Dados, 2026.

> Resultado analítico baseado em dados abertos e em parâmetros aprovados pela autora. Não mede a qualidade do serviço nem substitui diagnóstico de campo.

## 1. Resumo

O projeto estuda quão longe cada setor censitário do município inteiro de São Paulo está do serviço de ônibus programado no GTFS da SPTrans, e quantas pessoas vivem ali. O pacote entregue com este relatório contém um método documentado, uma implementação em Python, testes escritos, um protótipo de app somente leitura, um gerador de mapa offline e uma apresentação. **Não contém resultados finais**: nenhum ranking foi calculado, porque os parâmetros do método que a autora ainda não aprovou ficam deliberadamente `pending`, e o código se recusa a adivinhá-los.

## 2. Perguntas que o projeto responde

As sete perguntas orientadoras do professor são respondidas como um **estudo de caso dentro da análise municipal** (áreas propostas: Grajaú, principal; Parelheiros, contraste; a autora as confirma). Detalhe e fontes: `docs/professor-questions.pt-BR.md`.

| # | Pergunta | Onde está | Estado |
|---|---|---|---|
| 1 | Por que o bairro? | Critérios propostos; sem limiar aprovado | Pendente |
| 2 | População | Soma de `v0001` dos seus setores; a camada tem `NM_BAIRRO`/`NM_DIST`; coincidência com as áreas escolhidas desconhecida nos materiais fornecidos | Pendente |
| 3 | Chegada do trem | Grajaú: estação da Linha 9-Esmeralda reaberta em 21/04/2008; Parelheiros: nenhuma encontrada | Pesquisa externa, a confirmar |
| 4 | Ferramentas | Python 3.12, pandas, geopandas, pyogrio, shapely, scipy, pyyaml, MapLibre GL JS, pytest, ruff | Verificado (não executado de ponta a ponta) |
| 5 | Tempo até Sé, Pinheiros, Barra Funda | Não respondida como pedida: distância em linha reta, não viagem; minutos exigem velocidade aprovada | Pendente |
| 6 | Previsão | Parelheiros: extensão da Linha 9 em estudo (13/04/2026), sem aprovação, data ou custo; Grajaú não pesquisado | Pesquisa externa, a confirmar |
| 7 | Solução proposta | Duas hipóteses (extensão de trem; ônibus alimentador); efeito desconhecido; teste não implementado | Pendente |

## 3. Problema e usuários

Uma frase como "a parada fica a 500 m" diz pouco sobre a rua: declives, falta de calçada e travessias não estão nos dados. O projeto torna explícita a pergunta distância-e-pessoas, sendo honesto sobre o que deixa de fora. Leitores pretendidos (personas fictícias até agora): estudantes e pesquisadoras, grupos comunitários, avaliadores. Se usuários reais querem isso é desconhecido nos materiais fornecidos.

## 4. Dados

| Fonte | Uso | Ponto em aberto |
|---|---|---|
| Censo 2022 do IBGE, setores censitários | `v0001` ("Total de pessoas") e geometria, EPSG:31983 após o preparo | Total primário, versão e data de referência a confirmar |
| GTFS da SPTrans | Paradas e partidas programadas (feed baseado em frequências) | Data e completude do feed desconhecidas |
| GeoSampa | Camadas de contexto | Data e licença pendentes |

O Censo e o feed de transporte têm datas de referência diferentes. Os dados são agregados por setor; nenhum dado pessoal é tratado.

## 5. Método

1. Setores e paradas são colocados em um CRS métrico (EPSG:31983).
2. **Resultado A** (binário): o ponto representativo do setor está dentro da distância aprovada de uma parada elegível. Uma parada é elegível se tem partidas programadas suficientes na janela de serviço aprovada; cada viagem (run) do GTFS é contada uma vez.
3. **Resultado B** (territorial): fração da área do setor dentro da união dos buffers das paradas, sem dupla contagem de sobreposições. Geometrias inválidas não recebem valor e não são reparadas.
4. **Dois rankings separados**, sem pontuação combinada nem pesos: pior acessibilidade (maior distância) e maior número estimado de pessoas afetadas (`v0001 × (1 − B)`, somente sob uma hipótese de distribuição uniforme aprovada; estimativa agregada, nunca contagem exata).

A elegibilidade dos rankings é `v0001 > 0`, sem corte adicional. Zeros são mantidos sem imputação ("população registrada igual a zero"); ausente não é zero. Nenhum minuto é calculado: *Conversão em minutos não realizada: velocidade de caminhada pendente de aprovação.*

## 6. Decisões

| Aprovadas pela autora | Pendentes (nenhum valor fixado no código) |
|---|---|
| Município inteiro; população primeiro, cobertura como comparação | Limiar de distância (candidatos para comparação: 400, 500, 800, 1.000 m) e fronteira inclusiva/exclusiva |
| `v0001` = "Total de pessoas"; zeros preservados | Velocidade de caminhada (candidatas 3,6; 4,8; 5,4 km/h) |
| Elegibilidade `v0001 > 0`; dois rankings separados | Janela de serviço, papel da frequência, distância radial como base |
| | Hipótese de distribuição uniforme; desempates; as 3 geometrias inválidas (reparo suspenso) |

## 7. Evidências e seus limites

| Afirmação | Onde foi verificada | Estado |
|---|---|---|
| 27.301 setores; soma de `v0001` = 11.451.999; 412 zeros registrados (373/1/32/6); 3 geometrias inválidas (`355030842000772`, `355030857000168`, `355030858000491`) | Execução anterior do `src/data/prepare_ibge.py` e verificações relatadas pelo Claude no ambiente de revisão | **Não reproduzidas no Mac da autora** |
| Verificações estáticas do código novo (lint, sintaxe, leitura dos arquivos) | Ambiente de revisão, 2026-11-23 | Feitas; não mostram que algo funciona |
| Testes unitários, de integração e com dados reais | Escritos | **Não executados**; não existem contagens de aprovados ou reprovados |
| App, mapa, apresentação, notebooks | Escritos | Não executados em navegador ou kernel pelo autor do pacote |

Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária.

## 8. Limites de interpretação

Parada não é serviço; o GTFS é oferta programada. Linha reta não é rota a pé. O ponto representativo não é onde todos moram. Estimativas de pessoas dependem de uma hipótese. Sobre bairros, usar "baixo acesso". O Censo e os feeds têm datas diferentes.

## 9. Governança e privacidade

O pipeline é baseado em regras; não há modelo treinado. Cada execução registra hashes das entradas, estado dos parâmetros e versões dos pacotes; saídas nunca são sobrescritas em silêncio; uma pessoa revisa qualquer número antes da publicação. A LGPD (Lei 13.709/2018) e o AI Act da UE (Regulamento (UE) 2024/1689) são lidos como referências de boa prática; o cronograma do AI Act ainda se movia nas fontes consultadas, e a situação do PL 2338/2023 na Câmara não foi verificada. **Nenhuma afirmação de conformidade legal ou de validação de mercado é feita.**

## 10. Próximos passos

1. Rodar preparação e testes no Mac (`docs/mac-guide.pt-BR.md`) e registrar o resultado.
2. Decidir cada parâmetro pendente com justificativa escrita.
3. Rodar o pipeline e revisar cada saída à mão.
4. Confirmar com o professor as exigências não verificadas.
5. Mostrar o resultado a alguns leitores reais antes de afirmar utilidade.

## Fontes

Documentos do repositório: `docs/methodology_proposal_pt.md`, `docs/data-validation.md`, `docs/governance.pt-BR.md`, `assets/dataset-sources-and-downloads.md`. Externas: [Lei 13.709/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm); [Parlamento Europeu, junho de 2026](https://www.europarl.europa.eu/news/en/press-room/20260611IPR45207/ai-act-ep-approves-simplification-measures-and-nudifier-app-ban); [Senado, PL 2338/2023](https://www25.senado.leg.br/web/atividade/materias/-/materia/157233).
