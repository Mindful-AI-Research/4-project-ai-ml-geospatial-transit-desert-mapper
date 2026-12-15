# Velocidade de caminhada: registro de decisão

**Estado:** decidido pela autora em 06/12/2026 (o professor orientador deixou a escolha para a autora, como parte da avaliação).
**Escopo:** um cenário para converter distância em linha reta em minutos a pé. **Não** é resultado medido e **não** é rota.

## Decisão

| Cenário | Velocidade | 400 m | 1.000 m | Papel |
|---|---|---|---|---|
| Lento | 3,6 km/h (1,0 m/s) | 6,7 min | 16,7 min | Mobilidade reduzida, idosos; sensibilidade |
| **Central** | **4,8 km/h (1,33 m/s, 80 m/min)** | **5,0 min** | **12,5 min** | **Premissa de planejamento (adotada)** |
| Rápido | 5,4 km/h (1,5 m/s) | 4,4 min | 11,1 min | Limite otimista; sensibilidade |

Fórmula: `t (min) = d (m) ÷ (v (km/h) × 1000 ÷ 60)`. Exemplo: 400 ÷ (4,8 × 1000 ÷ 60) = 400 ÷ 80 = 5,0 min.

## Por que essa escolha

1. Um único valor esconde uma suposição; três valores mostram o quanto a resposta depende dela (análise de sensibilidade).
2. Até onde a autora sabe, 4,8 km/h é um valor convencional em planejamento de acessibilidade a pé, o que facilita a justificativa.
3. O cenário lento mantém no radar quem mais depende do transporte público, em linha com a abordagem centrada no humano do projeto.

## Limites (devem acompanhar todo minuto exibido)

- Os valores são premissas convencionais da literatura de planejamento, **não medidas em São Paulo**. A citação específica ainda precisa ser verificada antes de ser usada (desconhecido nos materiais fornecidos).
- A distância é em linha reta (EPSG:31983). Ignora relevo, travessias, condição das calçadas e segurança.
- Tempo de ônibus, trem ou metrô **não** é estimado: exige roteirização e horários (só o feed de ônibus da SPTrans está no projeto).
- Todo valor em minutos é rotulado "cenário"; nenhum é resultado.

## Item em aberto

A configuração do pipeline ainda precisa receber o valor (`parameters.yaml`) e os testes precisam rodar de novo antes de o código produzir minutos. Até lá, os minutos aparecem só como cenários rotulados na apresentação e nos documentos.
