# Ferramentas avaliadas

Espelho em inglês: [`tools-evaluation.md`](tools-evaluation.md) (original). Avaliadas em 2026-11-19 e 2026-11-23 apenas por leitura de fontes. **Nada foi instalado nem executado.** Os comandos de instalação estão em [`development-tools-setup.md`](development-tools-setup.md) (mantido como inspecionado, não instalado). As decisões são da dona do projeto.

| Ferramenta | O que as fontes dizem | Adequação a este projeto | Licença | Estado |
|---|---|---|---|---|
| Humanizer (`blader/humanizer`, commit `a32f244`) | Skill para editar texto para soar natural; instalação documentada como plugin do Claude Code | Opcional, para a redação final de READMEs e do relatório. Nunca em código, caminhos, nomes de campos ou números. Não serve para burlar detectores de IA | MIT (arquivo do repositório) | Inspecionada, instalação pendente |
| Grill Me (`grill-me`, em `mattpocock/skills`, commit `abeeaf9`) | Chama a skill `grilling`: rodadas de perguntas numeradas com resposta recomendada; só roda quando invocada | Útil para testar as decisões pendentes (limiar, janela, hipótese) uma a uma com a autora | MIT | Inspecionada, instalação pendente |
| Matt Pocock Skills (`mattpocock/skills`) | Coleção de skills de engenharia (contém o Grill Me) | Opcional. Escolher um método de instalação por agente, senão cada skill aparece duas vezes | MIT | Inspecionada, instalação pendente |
| VoiceStudio (`debpalash/VoiceStudio`, commit `f08b69c`) | App de desktop com backend local; opção pt-BR; nenhum endpoint de síntese de voz documentado no que foi lido | Desnecessário: a apresentação é entregue sem áudio. Opcional depois, para narração | **AGPL-3.0-only** para o app; termos dos modelos separados e marcados como não comerciais em alguns motores; clonar voz só com permissão do dono | Avaliada, integração **não** buscada |
| ScrollCraft (`nateherkai/scroll-craft`, conforme a listagem do skillsllm.com) | Skill de agente para sites com rolagem; JavaScript; instalação por clone ou como plugin | Não usada. A apresentação é um conjunto de slides simples, controlado pelo teclado; efeitos de rolagem acrescentariam movimento sem evidência e uma dependência | Não informada na listagem; conferir o repositório | Encontrada; não inspecionada no repositório |
| Laya | As buscas retornam vários produtos sem relação (uma ferramenta de ações para Slack/Gmail de código aberto, um modelo em um gateway, um app móvel, outros) | Não dá para dizer qual era a intenção | Desconhecido nos materiais fornecidos | **Não identificada.** Necessário: o link exato, enviado pela autora |

## Referência estudada: apresentação do HabitSync (`agentb_-voice.html`)

Lida só como referência de design e de mecanismos. Observado: um único arquivo HTML com React embutido, notas de fala em sobreposição na mesma janela (sem visão separada do apresentador), voz do navegador com uma alternativa não oficial do Google Tradutor, link do Google Fonts, script da Netlify e um MP3 embutido. **Não reutilizados:** conteúdo, marca, música, scripts externos e o endpoint de voz não oficial. A apresentação deste projeto usa JavaScript simples, fontes do sistema, nenhum áudio e nenhuma requisição externa.

## Referência estudada: apresentação e README do Helipad

Usados só para estrutura (botões de idioma, ordem das seções). Nenhum dado, imagem, divisor, resultado ou aviso de segurança do Helipad foi copiado.

## Recomendação

Não adotar nenhuma delas como dependência. Se a autora quiser ajuda com a redação, o Humanizer é a opção de menor risco; para fechar as decisões em aberto, o Grill Me se encaixa. Ambas exigem que ela mesma instale, depois de ler os comandos em `development-tools-setup.md`.
