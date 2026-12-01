# Produto: FabiWay

Espelho em inglês: [`product.md`](product.md) (original). Proposta para a camada de app sobre a análise do São Paulo Transit Desert Mapper. Não há validação de mercado; nada abaixo é resultado.

## Problema

Quem decide onde morar, trabalhar ou defender mais serviço não tem um jeito fácil de ver quão longe cada parte de São Paulo está do serviço de ônibus programado, e a resposta usual ("a parada fica a 500 m") esconde o que a linha reta deixa de fora.

## Usuários (personas fictícias, sem pessoas reais)

| Persona | Necessidade | O que o protótipo entrega hoje |
|---|---|---|
| Estudante ou pesquisadora | Números reprodutíveis e documentados | Pipeline, auditoria, proveniência, metodologia |
| Grupo comunitário ou de interesse público | Um mapa e dois rankings claros para discutir | Mapa offline; rankings quando os parâmetros forem aprovados |
| Professor ou avaliador | Evidência de rigor | Portão de aprovação, testes (escritos), notas de governança |

Se essas personas correspondem a usuários reais: Desconhecido nos materiais fornecidos. Necessário: entrevistas ou retorno de leitores, ainda não planejados.

## Proposta de valor

Números honestos: os resultados só aparecem com parâmetros que a autora aprovou; todo limite está à vista; nenhuma pontuação combinada esconde trade-offs.

## Escopo do protótipo (hoje)

O app agora é um repositório separado, o [FabiWay](https://github.com/Mindful-AI-Research/5-project-ai-ml-geospatial-FabiWay-app): visualizador Streamlit somente leitura (inglês padrão, espelho em português) da saída do `app-bundle`: situação dos parâmetros, método, auditoria dos dados, rankings, link para o mapa offline, governança. Não calcula nada e não chama serviço externo.

## Fora de escopo

Planejamento de rotas, chegadas em tempo real, contas, dados pessoais, pagamentos, notas de segurança ou acessibilidade, qualquer coisa descrita como validada por usuários.

## Próximos passos do produto (proposta)

1. A autora aprova ou altera os parâmetros pendentes. 2. Executar o pipeline no Mac e revisar as saídas à mão. 3. Decidir a primeira visão pública (mapa + dois rankings com avisos). 4. Coletar retorno de alguns leitores reais antes de qualquer afirmação de utilidade.
