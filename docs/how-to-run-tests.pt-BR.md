# Como rodar os testes dos dois repositórios (passo a passo para leigos)

Espelho em inglês: [`how-to-run-tests.md`](how-to-run-tests.md). Escrito em 2026-12-24.

**Para que serve.** Um teste automático é um "corretor" que confere se o código ainda faz o que deveria. Aqui você roda o corretor dos dois repositórios e anota a contagem de testes aprovados.

**Aviso.** Estes comandos foram escritos e revisados, mas esta página não registra nenhuma execução. O resultado real é o que aparece no seu computador. Resultado de teste não mede a qualidade do serviço de transporte nem substitui avaliação de campo.

## Antes de começar: o que é o `<PASTA_DO_REPO>`

Todo caminho de pasta neste guia aparece como `<PASTA_DO_REPO>`. Isso é só um marcador. **Você não digita esse texto.** No Terminal você vai arrastar a pasta do Finder para dentro da janela, e o caminho certo é escrito sozinho. Assim o guia serve para qualquer computador, em qualquer pasta.

Os dois repositórios:

| Repositório | Nome da pasta | O que é |
|---|---|---|
| 4 | `4-project-ai-ml-geospatial-transit-desert-mapper` | o cálculo (pipeline), notebooks, testes e decks |
| 5 | `5-project-ai-ml-geospatial-FabiWay-app` | o app Streamlit |

**Regra de ouro:** os testes sempre rodam a partir da **pasta de cima** do repositório (a que tem o `README.md`), nunca de dentro da pasta `tests/`.

## Parte 1. Repositório 4 (Transit Desert Mapper)

**Passo 1. Abra o Terminal.** Aperte `Command + Espaço`, digite `Terminal` e aperte Return.

**Passo 2. Entre na pasta do repositório 4.**
Digite `cd ` (as letras c, d e um espaço) e **arraste a pasta do repositório 4 do Finder para a janela do Terminal**. Aperte Return.

Conferência:
```bash
ls
```
Você deve ver `README.md`, `src`, `tests`, `config`, `pytest.ini`. Se não vir, você está na pasta errada: volte ao Passo 2.

**Passo 3. Confira o Python.**
```bash
python3.12 --version
```
Deve aparecer `Python 3.12.x`. Se aparecer "command not found", instale o Python 3.12 pelo site python.org (Downloads, instalador para macOS), feche e abra o Terminal e repita.

**Passo 4. Crie o "quartinho" isolado do projeto** (chamado ambiente virtual). Isso só se faz uma vez por repositório.
```bash
python3.12 -m venv .venv
```

**Passo 5. Entre no quartinho.**
```bash
source .venv/bin/activate
```
O começo da linha passa a mostrar `(.venv)`. Se não mostrar, o Passo 5 não funcionou.

**Passo 6. Instale as peças que os testes precisam.**
```bash
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```
Pode demorar alguns minutos. É normal aparecer muito texto.

**Passo 7. Rode os testes e guarde o resultado num arquivo na sua Mesa (fora do repositório).**
```bash
python -m pytest -q 2>&1 | tee ~/Desktop/pytest_repo4.txt
```
O resultado aparece na tela e uma cópia é salva em `pytest_repo4.txt` na Mesa.

**Passo 8. Leia a última linha.**
- Esperado, com todos os arquivos da versão 3 do pacotão já aplicados: **145 passed, 5 skipped**.
- Se você ainda não aplicou o pacotão, o esperado é **129 passed, 5 skipped**.
- `skipped` (pulado) é normal: 5 testes de `real_data` são pulados quando a camada de dados reais não está presente. Isso não é erro.
- `failed` (falhou) é o que importa: anote o nome do teste.

**Passo 9. Saia do quartinho.**
```bash
deactivate
```

## Parte 2. Repositório 5 (FabiWay App)

Faça tudo de novo, **mas na pasta do repositório 5**. Cada repositório tem o seu próprio `.venv`. Não reuse o do repositório 4.

**Passo 10.** Abra uma janela nova do Terminal (ou rode `deactivate` antes). Digite `cd `, arraste a pasta do **repositório 5** e aperte Return. Confira com `ls`: deve aparecer `app`, `tests`, `README.md`, `pytest.ini`.

**Passo 11. Crie e ative o ambiente.**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

**Passo 12. Instale.**
```bash
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```

**Passo 13. Rode os testes e salve.**
```bash
python -m pytest -q 2>&1 | tee ~/Desktop/pytest_repo5.txt
```

**Passo 14. Leia a última linha.** Na última execução registrada (2026-12-01) deram **17 passed**. Com as mudanças do app, o número pode ser maior. Qualquer número está certo, desde que não haja `failed`. Anote o número exato e a data de hoje.

**Passo 15. Saia.**
```bash
deactivate
```

## Quando algo dá errado

| O que você vê | O que significa | O que fazer |
|---|---|---|
| `command not found: python3.12` | O Python 3.12 não está instalado | Instale pelo python.org e abra um Terminal novo |
| `No module named pytest` ou `No module named geopandas` | O quartinho não está ativo ou a instalação não terminou | Rode `source .venv/bin/activate` e depois o Passo 6 ou 12 de novo |
| `no tests ran` ou `file or directory not found: tests` | Você está na pasta errada | Rode `pwd` e `ls`; volte ao Passo 2 ou 10 |
| Muitos `skipped` além de 5 | Faltam arquivos do pacote (por exemplo os decks em `presentation/`) | Confira se aplicou os zips da versão 3 |
| `failed` | Um teste não passou | Copie o nome do teste e o texto vermelho e me envie |
| `externally-managed-environment` | Você tentou instalar fora do `.venv` | Confira o `(.venv)` no começo da linha |

Nada aqui apaga, publica ou conserta arquivos. Se travar, feche o Terminal: nenhum arquivo do projeto foi alterado, só foi criada a pasta `.venv`, que o `.gitignore` deve ignorar (confira com `git status`).

## O que me enviar

1. Os arquivos `pytest_repo4.txt` e `pytest_repo5.txt` da sua Mesa, ou só a última linha de cada um (por exemplo `145 passed, 5 skipped in 12.3s`).
2. A data em que rodou.

Com isso eu atualizo a linha de testes dos READMEs, os slides de testes dos decks e o selo do repositório 5.
