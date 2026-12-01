# Governança, privacidade e notas de IA responsável

Espelho em inglês: [`governance.md`](governance.md) (original). Escrito em 2026-11-23. Esta é uma nota de governança do projeto, **não é aconselhamento jurídico nem declaração de conformidade**. Nenhuma afirmação de conformidade legal ou de validação de mercado é feita.

## 1. Finalidade e uso pretendido

| Item | Declaração |
|---|---|
| Uso pretendido | Estudar e comunicar diferenças no acesso programado a ônibus entre setores censitários de São Paulo, para fins acadêmicos e discussão de interesse público, sempre com o aviso analítico |
| Fora de escopo | Decidir quem recebe um serviço; avaliar pessoas, domicílios ou moradores de um bairro; operação em tempo real; planejamento de rota para passageiros; afirmações sobre qualidade do serviço, segurança ou acessibilidade; qualquer uso que estigmatize áreas |
| Aviso exibido com os resultados | "Resultado analítico baseado em dados abertos e em parâmetros aprovados pela autora. Não mede a qualidade do serviço nem substitui diagnóstico de campo." |
| Regra de redação | Dizer "baixo acesso" para áreas, nunca rótulos que culpem moradores |

## 2. O que o sistema é (e não é)

Verificado no código: um pipeline determinístico baseado em regras (distância, união de buffers, ordenação). **Não contém modelo treinado.** O selo "ML benchmark in progress" do README anterior foi retirado dos novos READMEs porque este pacote não tem modelo. Qualquer modelo futuro precisaria de data card, avaliação e revisão próprios.

## 3. Privacidade (LGPD, Lei 13.709/2018)

| Pergunta | Resposta segundo as fontes | Limite |
|---|---|---|
| Há tratamento de dados pessoais? | As entradas são contagens do IBGE por setor (agregados) e localizações de paradas de um feed público de transporte. Nenhuma pessoa é identificada ou visada. As personas dos documentos são fictícias | Leitura da autora, não parecer jurídico. A lei define dado pessoal como informação relacionada a pessoa natural identificada ou identificável (art. 5º, I) e diz que dado anonimizado não é dado pessoal, salvo se a anonimização puder ser revertida com esforço razoável (arts. 5º, XI e 12) |
| Risco de reidentificação | Setores muito pequenos, com contagens muito baixas, podem ser sensíveis em outros contextos; este projeto não publica dados por domicílio ou endereço | Não avaliado por especialista. Se o IBGE aplicou controle de divulgação às tabelas por setor: Desconhecido nos materiais fornecidos |
| Retenção e compartilhamento | Dados brutos e processados ficam fora do Git; só relatórios e agregados são versionados | Proposta de política |

Fonte: [Lei 13.709/2018, Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), consultada em 2026-11-23.

## 4. AI Act da UE (Regulamento (UE) 2024/1689)

O projeto é uma análise acadêmica brasileira. O Regulamento é registrado aqui apenas como referência de boa prática.

| Ponto | Estado conforme lido em 2026-11-23 |
|---|---|
| Cronograma | O Parlamento Europeu aprovou em 16 de junho de 2026 a simplificação "digital omnibus on AI", movendo a aplicação das obrigações de alto risco autônomas para 2 de dezembro de 2027 e das embarcadas para 2 de agosto de 2028. Naquele comunicado, o texto ainda precisava da adoção formal do Conselho; fontes secundárias informam a aprovação final do Conselho. Confirme a publicação no EUR-Lex antes de confiar em qualquer data |
| Classificação deste projeto | Sem modelo de IA; sem decisão sobre pessoas naturais. Não é apresentado como sistema de alto risco. Se algum dia for usado para alocar serviços públicos ou por uma autoridade pública, a classificação teria de ser reavaliada por pessoa qualificada |
| Práticas adotadas mesmo assim | Transparência sobre dados e limites, revisão humana de qualquer número publicado, parâmetros versionados, registros de proveniência das execuções |

Fonte: [Comunicado do Parlamento Europeu, junho de 2026](https://www.europarl.europa.eu/news/en/press-room/20260611IPR45207/ai-act-ep-approves-simplification-measures-and-nudifier-app-ban).

## 5. Brasil: projeto de lei de IA

O PL 2338/2023 (marco legal da IA) foi aprovado pelo Senado e enviado à Câmara dos Deputados em 17/03/2025; o registro do Senado não mostra etapa posterior, e a situação atual na Câmara **não foi verificada** aqui. Fonte: [Senado Federal, PL 2338/2023](https://www25.senado.leg.br/web/atividade/materias/-/materia/157233).

## 6. Registro de riscos

| Risco | Onde aparece | Mitigação no pacote | Residual |
|---|---|---|---|
| Tratar parada como serviço | README, mapa, app | avisos; GTFS definido como oferta programada | leitores ainda podem exagerar a leitura |
| Linha reta lida como rota a pé | Distâncias | rótulo "radial"; minutos bloqueados sem velocidade aprovada | o acesso real pode ser pior |
| Parâmetros pendentes preenchidos em silêncio | Pipeline | portão de aprovação; etapas bloqueadas saem com 2 | nenhum se o portão for mantido |
| Ausente tratado como zero | População | `NaN` preservado; testes | nenhum conhecido |
| Pontuação combinada esconde trade-offs | Rankings | dois rankings separados; teste proíbe colunas de pontuação | |
| Geometrias inválidas descartadas ou "consertadas" em silêncio | Cobertura | `NaN` + sinalização; sem reparo | 3 setores sem valor de cobertura |
| Datas de referência misturadas | Interpretação | documentado no README e nos docs | |
| Exagero nos resultados | Docs, slides | "Desconhecido nos materiais fornecidos"; nenhum resultado publicado | |
| Uso de ferramenta ou licença não verificada | Ferramentas | avaliação de ferramentas; nada instalado | |

## 7. Revisão humana e auditabilidade

Toda execução grava um bloco de proveniência (etapa, hora UTC, versões dos pacotes, commit do git se houver, SHA-256 das entradas, estado dos parâmetros). Uma pessoa deve revisar qualquer número antes de ele sair do repositório. Saídas não são sobrescritas sem `--overwrite`.

## 8. Itens de governança em aberto

Justificativa do limiar e da velocidade; total primário do IBGE; data e completude do GTFS; licenças do GeoSampa e da ARTESP; situação do PL de IA na Câmara; revisão da leitura da LGPD por especialista.
