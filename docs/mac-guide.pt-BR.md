# Guia para Mac (sem exigir experiência com terminal)

Espelho em inglês: [`mac-guide.md`](mac-guide.md) (original). Escrito em 2026-11-23.

**Leia primeiro.** Todo comando abaixo está *preparado*, **não executado** pelo autor deste pacote em nenhum Mac. A única execução anterior é a do `src/data/prepare_ibge.py`, relatada pelo Claude no próprio ambiente de revisão. Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária.

Nada aqui envia, publica, apaga ou repara coisa alguma. Copie o comando exatamente, cole no Terminal, aperte **Return** e leia o resultado antes do próximo passo. Se algo parecer errado, pare e guarde o texto da mensagem.

## Como ler um passo

Cada passo traz: **Onde** (pasta), **Comando**, **Para quê**, **Precisa de**, **Cria ou altera**, **Risco de sobrescrever**, **Como conferir**, **Estado**. "Estado: preparado" significa escrito e revisado aqui, nunca executado.

## Qual caminho?

| Caminho | Passos | Precisa de internet | Tempo (estimativa, não medido) |
|---|---|---|---|
| **Mínimo**: ver a apresentação e rodar os testes sintéticos | 1 a 8 | sim (pacotes) | 15 a 30 min |
| **Completo**: também refazer a camada do IBGE e auditá-la | 1 a 12 | sim (pacotes + arquivo de 90 MB) | 30 a 60 min |
| Bloqueado por decisões | 13 | não | depende de você |
| Exige autorização específica sua | 14 | | |

## Parte A: preparar (disponível de imediato)

**Passo 1. Abrir o Terminal.** Aperte `Command + Espaço`, digite `Terminal`, aperte Return. Aparece uma janela com uma linha terminando em `%`. Onde: qualquer lugar. Cria: nada. Estado: preparado.

**Passo 2. Ir para a pasta do repositório.** Onde: você vai indicar ao Terminal. Não sei onde você a guarda.
Digite `cd ` (as letras c, d e um espaço), depois **arraste a pasta do repositório do Finder para a janela do Terminal** (a que contém `README.md` e a pasta `src`) e aperte Return.
Conferir: digite `ls` e Return. Devem aparecer `README.md`, `src`, `data`, `docs`. Cria: nada. Estado: preparado.

**Passo 3. Ver o estado atual do repositório.**
```bash
git status
```
Para quê: saber o que já está alterado antes de adicionar arquivos. Cria: nada. Conferir: imprime o nome da branch e uma lista (ou "nothing to commit"). Se listar mudanças que você não esperava, pare e anote. Estado: preparado.

**Passo 4. Adicionar os arquivos da atualização.** O pacote de atualização (`transit-desert-mapper_update_vs_32acacd.zip`) contém só arquivos novos ou modificados.
Primeiro olhe dentro sem alterar nada. Coloque o ZIP na pasta Downloads e rode:
```bash
unzip -l ~/Downloads/transit-desert-mapper_update_vs_32acacd.zip | head -80
```
Depois copie os arquivos. O jeito mais fácil e seguro: dê dois cliques no ZIP no Finder, abra a pasta extraída, selecione tudo que há dentro e **arraste sobre a pasta do repositório segurando a tecla Option**. O Finder perguntará o que fazer com arquivos existentes: escolha **Mesclar** (não Substituir). Arquivos que serão **sobrescritos** por já existirem: `README.md`, `pytest.ini`, `requirements.txt`, `docs/data-validation.md`, `docs/methodology_proposal_pt.md`, `assets/dataset-sources-and-downloads.md` (lista completa em `docs/migration-and-removals.pt-BR.md`). Nada mais seu é tocado. Pastas ocultas (`.github`, `.devcontainer`) e o `.gitignore` não aparecem no Finder: aperte `Command + Shift + .` para exibi-los e confira se foram copiados.
Conferir:
```bash
git status
```
Você deve ver os arquivos modificados acima e muitos novos. Para ver uma mudança antes de aceitar: `git diff README.md`. Para desfazer um arquivo: `git restore README.md` (restaura só a versão antiga desse arquivo). Estado: preparado.

**Passo 5. Conferir o Python 3.12.**
```bash
python3.12 --version
```
Esperado: `Python 3.12.x`. Se disser "command not found", instale o Python 3.12 pelo site oficial (python.org, Downloads, instalador para macOS), abra o instalador e siga os passos, depois feche e reabra o Terminal e rode o comando de novo. O projeto exige 3.12 (`runtime.txt` diz `python-3.12`). Cria: nada (o instalador é uma instalação no seu Mac, escolha sua). Estado: preparado.

## Parte B: caminho mínimo

**Passo 6. Criar um ambiente isolado e instalar os pacotes.** Onde: pasta do repositório.
```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
```
Para quê: instalar as bibliotecas numa pasta privada `.venv`, não no Mac inteiro. Precisa de: internet. Cria: `.venv/` (ignorada pelo Git, pode ser apagada depois). Risco de sobrescrever: nenhum. Conferir: o prompt passa a começar com `(.venv)`; o último comando termina sem a palavra `ERROR`. Se um `ERROR` citar versão de pacote, copie a mensagem inteira: as versões foram escritas a partir do que existe no PyPI, mas **não foram testadas em conjunto**. Estado: preparado.
Cada vez que abrir uma nova janela do Terminal, rode `cd` (passo 2) e `source .venv/bin/activate` de novo.

**Passo 7. Listar os testes e depois rodá-los.**
```bash
python -m pytest --collect-only -q
python -m pytest
```
Para quê: primeiro ver que os testes são encontrados, depois rodar os unitários e de integração com dados **sintéticos** (o teste com dados reais é pulado por padrão). Cria: `.pytest_cache/`. Conferir: o fim da saída mostra uma linha como `N passed`. Falhas são possíveis: os testes foram escritos mas **nunca rodados**. Copie nomes e mensagens das falhas; não altere regras para fazê-los passar. Estado: preparado (a primeira execução será a primeira de todas).

**Passo 8. Ver a apresentação e a situação.**
```bash
open presentation/index.html
python -m transit_deserts status
```
O primeiro comando abre os slides no navegador: `?` mostra as teclas, `P` o painel Insight (fala de cada slide), com os botões ◀ ▶ ao lado, `L` o idioma. O segundo imprime quais parâmetros estão aprovados (todos começam `pending`). Conferir: os slides abrem e `N` mostra as notas. Estado: preparado; a apresentação **não** foi aberta em navegador pelo autor do pacote.

## Parte C: caminho completo (exige download)

**Passo 9. Obter o arquivo do IBGE (90.006.177 bytes).** No navegador abra:
`https://github.com/Mindful-AI-Research/4-project-ai-ml-geospatial-transit-desert-mapper/releases/download/data-v1/SP_setores_CD2022.tar.gz`
e mova o arquivo baixado para `data/raw/IBGE/` dentro do repositório. Confira a impressão digital:
```bash
shasum -a 256 data/raw/IBGE/SP_setores_CD2022.tar.gz
```
Esperado: `80134794eed52e47650bb2fd65f19ad294eacd130b22879a2e432b5a7f35173c`. Diferente significa arquivo outro ou danificado: pare. Cria: o arquivo (ignorado pelo Git). Estado: preparado; o link foi conferido a partir do ambiente de revisão.

**Passo 10. Extrair só o GeoPackage (nunca sobrescreve).**
```bash
tar -xzk -f data/raw/IBGE/SP_setores_CD2022.tar.gz -C data/raw/IBGE SP_setores_CD2022.gpkg
```
Cria: `data/raw/IBGE/SP_setores_CD2022.gpkg`. A opção `-k` preserva um arquivo existente. Conferir: `ls -lh data/raw/IBGE`. Estado: preparado.

**Passo 11. Rodar o preparo do IBGE.**
```bash
python src/data/prepare_ibge.py
```
Para quê: manter só o município de São Paulo (3550308), reprojetar para EPSG:31983, gravar `data/processed/ibge_sectors_sao_paulo_epsg31983.gpkg` e um relatório JSON. Cria: esses dois arquivos em `data/processed/`. Risco de sobrescrever: nenhum, o script se recusa a sobrescrever. Conferir: registra 27.301 setores. **Depois anote o resultado** (Parte F). Se funcionar, a frase "Reprodução local no Mac pendente: prepare_ibge.py não executado pela usuária." fica obsoleta e os docs devem ser atualizados. Estado: preparado; execução anterior só no ambiente do Claude.

**Passo 12. Auditar os setores e rodar a verificação com dados reais.**
```bash
python -m transit_deserts audit
python -m pytest -m real_data tests/real_data
```
Cria: `reports/audit/sector_audit.json`, `reports/audit/zero_population_sectors.csv`. Conferir: os testes com dados reais comparam com os valores registrados (27.301 setores; soma de `v0001` 11.451.999; 412 setores com zero como 373/1/32/6; três geometrias inválidas). Divergência não diz qual lado está errado: confira antes as versões dos arquivos. Repetir a auditoria exige `--overwrite`. Estado: preparado.

## Parte D: bloqueado por decisões metodológicas

**Passo 13. Métricas, rankings, mapa, cenários exploratórios.** Eles param com `BLOCKED` até você aprovar parâmetros em `config/parameters.yaml`. Cada parâmetro tem `value`, `status` e `approved_on`: preencha os três só quando tiver decidido e escrito o motivo. Necessários: `served_threshold_m`, `distance_boundary`, `service_window`, `frequency_role` (métricas); `ranking_distance_basis`, `ranking_tie_breakers` (ranking de acessibilidade); mais `uniform_distribution_hypothesis` (ranking de pessoas). Sem `walking_speed_kmh` nenhum minuto é calculado, por projeto. Depois:
```bash
python -m transit_deserts metrics
python -m transit_deserts rankings
python -m transit_deserts map
open data/processed/map/index.html
```
Não rode antes de decidir. Estado: bloqueado (decisões), não executado.

## Parte E: exige sua autorização específica

**Passo 14. Reparo de geometria.** Suspenso. Não está neste guia. Peça explicitamente se quiser. Também fora deste guia: `git commit`, `git push`, Releases, publicação. Faça isso só depois de revisar as mudanças, e nunca envie `.venv`, dados brutos nem `data/processed`.

## Opcional: notebooks (o app fica no [repositório do FabiWay](https://github.com/Mindful-AI-Research/5-project-ai-ml-geospatial-FabiWay-app))

```bash
python -m pip install -r requirements-notebooks.txt
python -m jupyterlab notebooks/
```
Os notebooks têm saídas vazias por projeto.

## Parte F: registrar o que aconteceu

Copie esta tabela para uma nota e preencha. É a evidência que substitui o "pendente".

| Passo | Data | Resultado (ok / erro) | Cópia da mensagem se erro |
|---|---|---|---|
| 6 instalação | | | |
| 7 testes | | N passed / N failed | |
| 8 slides | | | |
| 11 prepare_ibge | | setores contados | |
| 12 auditoria + dados reais | | | |

## O que não rodar

`rm -rf` em qualquer coisa; `git push`; `git reset --hard`; `sudo` em qualquer coisa; qualquer comando copiado de um site sem ler; reparo de geometria.
