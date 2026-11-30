# Roteiro de fala (impresso, privado)

Versão em inglês: [`oral-script.md`](oral-script.md). É o mesmo texto do painel 💡 Insight da apresentação, para imprimir e deixar ao seu lado como reserva: no HTML o painel aparece na mesma janela, então a plateia o vê se você compartilhar a tela. Tempo total estimado: cerca de 15 min 30 s (se passar do tempo, encurte os slides 3 e 13). Siglas aparecem com o significado entre parênteses; em voz alta, leia a explicação só na primeira vez.

## 1. O problema (~0:45)

Vou começar com uma frase que a gente ouve muito: “a parada fica a só quinhentos metros”. No mapa, isso parece perto. Na rua, pode ser uma ladeira, uma calçada que não existe, uma avenida difícil de atravessar.

Este é o FabiWay (o nome do protótipo de aplicativo; o projeto técnico se chama São Paulo Transit Desert Mapper, ou “mapeador de desertos de transporte de São Paulo”). Ele faz duas perguntas juntas: quem está longe do ônibus com horário programado, e quantas pessoas moram ali.

“Deserto de transporte” (uma região onde o acesso ao transporte público é baixo) é um termo de trabalho. Quando eu falar de um bairro, vou dizer “baixo acesso”, nunca “bairro ruim”.

E um aviso: tudo que vou mostrar é um resultado analítico com dados abertos. Ele não mede a qualidade do serviço e não substitui uma visita a campo.

## 2. Propósito e perguntas (~1:15)

Em duas frases: o projeto mostra, para cada setor censitário de São Paulo (a pequena área em que o Censo organiza a contagem de moradores), a que distância ele está de paradas de ônibus com serviço programado e quantas pessoas vivem ali.

O problema é que o baixo acesso costuma ser contado numa frase só, “fica a 500 metros”, e isso esconde quantas pessoas são afetadas e o que o mapa deixa de fora, como ladeira, calçada e travessia.

Aqui estão as sete perguntas que o professor pediu, numeradas do jeito que ele escreveu. Cada uma tem um estado: verificada, pesquisa externa a confirmar, ou pendente. E cada uma aponta para o slide em que eu respondo. Fui direta de propósito: algumas eu já respondo, outras eu só pesquisei, e outras ainda dependem de decisões minhas.

## 3. Para quem e o que muda (~1:00)

São três tipos de leitores: estudantes e pesquisadoras, grupos comunitários e avaliadores. Mas atenção: são personas, ou seja, perfis imaginados. Eu ainda não entrevistei pessoas reais, então não afirmo que existe demanda. Isso é desconhecido nos materiais que tenho.

O que muda é o método. Um parâmetro, como a distância que considero “perto”, só entra no cálculo se eu aprovar. Nada é chutado em silêncio.

E há dois rankings (listas ordenadas), nunca uma nota única: um mostra quem tem o pior acesso, o outro mostra onde há mais pessoas estimadas afetadas. Uma nota única esconderia escolhas atrás de pesos invisíveis.

## 4. Por que estas áreas (P1) (~1:00)

Pergunta 1: por que essas áreas? A análise cobre o município inteiro, urbano e rural. Dentro dele, abro dois estudos de caso, que são olhares mais de perto em duas áreas.

O Grajaú é a área principal: é periférico e tem estação de trem da CPTM (Companhia Paulista de Trens Metropolitanos, a empresa estadual dos trens) na Linha 9-Esmeralda, então as perguntas sobre trem e sobre tempo até as estações fazem sentido. Parelheiros é o contraste: também é periférico, mas não tem estação de trem, e uma extensão da linha de trem só está em estudo.

São propostas. Os critérios são periferia, população, poucas paradas programadas, presença de trem e dados disponíveis. Eles ainda precisam ser conferidos nos dados, e nenhum tem limiar aprovado. Eu confirmo as áreas depois dessa conferência.

## 5. Dados (~1:00)

Três fontes. A primeira é o Censo 2022 do IBGE (Instituto Brasileiro de Geografia e Estatística, o órgão que realiza o Censo), que traz a população de cada setor na coluna v0001 (coluna do IBGE chamada “Total de pessoas”, o número de moradores do setor) e o desenho dos setores. A segunda é o GTFS (General Transit Feed Specification, o formato aberto em que as empresas de transporte publicam paradas, linhas e horários programados) da SPTrans (São Paulo Transporte, a empresa da Prefeitura que gerencia os ônibus da cidade), que diz onde ficam as paradas e em que horários passam os ônibus. A terceira é o GeoSampa (portal de mapas e dados geográficos da Prefeitura de São Paulo), que uso só como contexto, para distritos e estações.

Digo em voz alta os pontos em aberto, porque isso dá confiança: o total oficial do IBGE com versão e data, a data e a completude do feed de ônibus, e as licenças ainda precisam ser confirmados. O Censo e o feed têm datas diferentes.

Sobre a pergunta 2, a população de um bairro: o arquivo do IBGE tem NM_BAIRRO e NM_DIST (colunas do arquivo do IBGE com o nome do bairro e o do distrito), mas ainda não conferi se estão preenchidas e se batem com as áreas que escolhi. Por isso essa resposta está pendente.

## 6. Método (~1:15)

O método tem quatro passos. Primeiro, coloco setores e paradas em um sistema de coordenadas em metros, o EPSG:31983 (código de um sistema de coordenadas em metros, o SIRGAS 2000 / UTM zona 23 Sul, que cobre a região de São Paulo), porque medir distância em graus de latitude e longitude não dá resultado confiável.

Segundo, o resultado A: o ponto representativo do setor (um ponto dentro da área que a resume) está dentro da distância aprovada de uma parada elegível? A resposta pode ser sim, não ou indeterminado.

Terceiro, o resultado B: que fração da área do setor está dentro dos círculos de distância desenhados ao redor das paradas (os chamados buffers), sem contar duas vezes onde os círculos se sobrepõem.

Quarto, os rankings, só com setores de população acima de zero. Repare: distância em linha reta não é caminho a pé, e por isso não mostro minutos. A velocidade de caminhada ainda precisa da minha aprovação.

## 7. Decisões (~1:00)

Aqui separo o que está decidido do que está aberto. Decidido: o escopo é o município inteiro, a população vem primeiro e a cobertura do território é a comparação, as áreas com população registrada igual a zero ficam como estão, sem preenchimento, e são dois rankings separados.

Em aberto, e sem nenhum valor fixado no código: a distância limite, que tem candidatas de 400, 500, 800 e 1.000 metros; se a fronteira é inclusiva ou exclusiva; a velocidade de caminhada, com candidatas de 3,6, 4,8 e 5,4 quilômetros por hora; a janela de horário do serviço; a hipótese de distribuição uniforme da população; os critérios de desempate; e três setores com geometria inválida, que não serão consertados sem nova autorização.

Essa lista é a prova de que o código não chuta parâmetros.

## 8. Evidências (~1:15)

Preciso ser exata sobre a origem dos números. Estes valores vieram de uma execução anterior, relatada pela assistente de IA Claude: 27.301 setores, soma da população de 11.451.999 pessoas, 412 setores com população registrada igual a zero e 3 com geometria inválida.

Eu ainda não reproduzi isso no meu computador. Os testes do código novo foram escritos, mas ainda não foram executados, então não existem contagens de aprovados ou reprovados.

E ainda não há rankings: eles só serão calculados depois que eu aprovar os parâmetros. Prefiro mostrar isso com clareza a mostrar números que pareçam mais finais do que são.

## 9. Ficha do território (P2, P3, P6) (~1:30)

Esta é a ficha do território, com as perguntas 2, 3 e 6. Cada linha tem um selo de estado e eu vou ler o selo em voz alta.

Pergunta 2, população: pendente. A conta é somar a coluna v0001 (coluna do IBGE chamada “Total de pessoas”, o número de moradores do setor) dos setores da área, mas ainda não conferi o bairro e o distrito nos dados. O total do município, 11.451.999, está aqui só como contexto.

Pergunta 3, quando o trem chegou: no Grajaú, a estação atual da Linha 9-Esmeralda foi reconstruída e reaberta em abril de 2008. Existiu antes uma estação da FEPASA (Ferrovia Paulista S.A., antiga empresa ferroviária do estado), desativada em dezembro de 2001, e a fonte que li dá dois anos diferentes para a abertura. Em Parelheiros, não encontrei estação de trem.

Pergunta 6, previsão de melhora: em abril de 2026, o governador disse que a concessionária concluía estudos para estender a Linha 9 em direção a Parelheiros. Não há aprovação, data nem custo informados. Para o Grajaú, ainda não pesquisei.

Tudo isso vem de fontes da web e precisa ser confirmado com a CPTM (Companhia Paulista de Trens Metropolitanos, a empresa estadual dos trens) ou o Metrô antes do relatório final.

## 10. Benchmark e proposta (P5, P7) (~1:30)

A pergunta 5 pede o tempo de uma pessoa do ponto mais distante até a Sé, Pinheiros e Barra Funda. Quero ser transparente: o meu método dá distância em linha reta, e não uma viagem de verdade, com ônibus, espera e baldeação.

O que posso oferecer é um benchmark (uma comparação de referência) exploratório: a distância em linha reta do ponto mais distante da área até a parada mais próxima e até as três estações. Minutos só aparecem se eu aprovar uma velocidade de caminhada, e mesmo assim serão uma conta de distância dividida pela velocidade, não um tempo real. O tempo real exige um programa de cálculo de rotas sobre o GTFS (General Transit Feed Specification, o formato aberto em que as empresas de transporte publicam paradas, linhas e horários programados), que é o próximo passo.

Pergunta 7, a solução: apresento duas hipóteses. Uma é estender uma linha de trem que já chega a um bairro vizinho. A outra é criar uma linha de ônibus ou micro-ônibus que leve a área até a estação mais próxima. Não afirmo que funcionariam: o efeito é desconhecido, e o teste, que seria recalcular os resultados A e B com paradas hipotéticas, ainda não está implementado.

## 11. Ferramentas (P4) (~1:00)

Pergunta 4, as ferramentas. A linguagem é Python 3.12. Para dados e geometria uso pandas (biblioteca de tabelas de dados), geopandas (tabelas de dados que também guardam formas de mapa), pyogrio (leitor de arquivos geográficos), shapely (biblioteca de formas geométricas, como pontos, linhas e áreas), scipy (biblioteca de cálculo científico, aqui usada para achar a parada mais próxima) e pyyaml (leitor dos arquivos de configuração).

O mapa interativo usa MapLibre GL JS (biblioteca livre que desenha mapas interativos no navegador) e é um único arquivo HTML que funciona sem internet, sem carregar nada de terceiros. O aplicativo, o FabiWay, fica em repositório próprio e é somente de leitura (é feito em Streamlit, ferramenta que cria aplicativos web em Python): mostra a situação, a auditoria dos dados e os rankings, que aparecem como “bloqueados” enquanto faltarem decisões. Isso não é erro, é o portão de aprovação funcionando.

Para qualidade, uso pytest (ferramenta de testes automáticos), ruff (verificador de erros e de estilo do código), GitHub Actions (automação do GitHub que roda os testes a cada envio de código) e JupyterLab (ambiente de cadernos que misturam código, texto e gráficos). Tudo está escrito, mas ainda não foi executado de ponta a ponta.

## 12. Limites (~1:00)

Este é o slide que protege o trabalho, então vou devagar. Uma parada não é um serviço: o GTFS (General Transit Feed Specification, o formato aberto em que as empresas de transporte publicam paradas, linhas e horários programados) mostra a oferta programada, não o ônibus que realmente passou. Uma linha reta não é um caminho a pé. O ponto representativo não é onde todo mundo mora. Estimativas de pessoas dependem de uma suposição que ainda não aprovei. E o Censo e o feed de transporte têm datas diferentes.

Por isso, ao falar de bairros, uso “baixo acesso”, e nunca digo que um bairro é “o pior”.

## 13. Governança (~0:45)

Sobre governança e privacidade. Os dados são agregados por setor, então não trato dado pessoal. O pipeline (a sequência automática de passos) é baseado em regras, e não há modelo de inteligência artificial treinado. Cada execução registra as entradas e o estado dos parâmetros, nada é sobrescrito em silêncio e uma pessoa revisa qualquer número antes de ele ser publicado.

Leio a LGPD (Lei Geral de Proteção de Dados, Lei 13.709 de 2018) e o AI Act (Regulamento de Inteligência Artificial da União Europeia) como referências de boa prática. Isso não é uma declaração de conformidade legal nem de validação de mercado, e a situação do projeto de lei brasileiro de inteligência artificial não foi verificada.

## 14. Próximos passos (~0:45)

Os próximos passos são honestos e curtos. Um: rodar a preparação e os testes no meu computador e registrar o resultado. Dois: decidir cada parâmetro em aberto, com justificativa escrita. Três: rodar o pipeline e revisar cada saída à mão. Quatro: confirmar com o professor as exigências que ainda não verifiquei e confirmar as fontes de trem com a CPTM (Companhia Paulista de Trens Metropolitanos, a empresa estadual dos trens) e o Metrô. Cinco: mostrar o resultado a leitores reais antes de afirmar que é útil.

O prazo registrado do projeto é 5 de dezembro de 2026.

## 15. Encerramento (~0:30)

Fecho com a ideia que abriu: o mapa diz que é perto, a calçada discorda. O que este projeto tenta fazer é deixar essa discordância visível, com números que cada pessoa possa conferir e com todos os limites à vista.

Obrigada. Fico à disposição para perguntas, e se alguma depender de uma decisão que ainda não tomei, eu digo isso claramente.
