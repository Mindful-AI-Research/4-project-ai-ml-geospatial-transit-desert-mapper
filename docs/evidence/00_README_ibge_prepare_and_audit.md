# 00. IBGE data preparation and audit / Preparação e auditoria dos dados do IBGE

Notebook: `00_ibge_prepare_and_audit_colab.ipynb`

<br>

## English

### Purpose
Document, with reproducible evidence, how the IBGE Census 2022 sector file for the municipality of São Paulo is prepared and audited before use in the project.

### How to reproduce
1. Open the notebook in Google Colab.
2. Run **Runtime → Restart session and run all**.
3. The notebook downloads `SP_setores_CD2022.tar.gz` from release `data-v1`, extracts the `.gpkg`, runs the project's script `src/data/prepare_ibge.py` and recalculates the main measures independently.
4. Compare the output with the table below.

### Input
- File: `SP_setores_CD2022.tar.gz` (release `data-v1`).
- SHA-256 of the TAR: `80134794eed52e47650bb2fd65f19ad294eacd130b22879a2e432b5a7f35173c`.
- The raw file is not stored in the repository.

### Results
| Measure | Result |
|---|---|
| State layer rows | 103,620 |
| Sectors in São Paulo (`CD_MUN == 3550308`) | 27,301 |
| Resident total (`v0001`) | 11,451,999 |
| Sectors with registered zero in `v0001` | 412 |
| Empty geometries | 0 |
| Invalid geometries | 3 (all `Ring Self-intersection`) |
| Geometries repaired | none (`geometry_repaired: false`) |

The script's report (Step 3a) and the independent calculation (Step 4) gave the same values, and all five comparisons in Step 5a show `OK`.

### Files in this folder
- `00_README_ibge_prepare_and_audit.md`: this file.
- `audit.json`: result of the independent calculation (Step 5b).
- `ibge_sectors_sao_paulo_report.json`: report written by the project's script (Step 3a).

### Limits
- The notebook audits and reports; it does not repair geometries.
- The split of the zeros into categories and the household consistency check come from the local run and are not recalculated in the notebook.
- Results refer to this file version (Census 2022, São Paulo).

---

## Português

### Objetivo
Documentar, com evidência reproduzível, como o arquivo de setores do Censo 2022 do IBGE para o município de São Paulo é preparado e auditado antes do uso no projeto.

### Como reproduzir
1. Abra o notebook no Google Colab.
2. Execute **Runtime → Restart session and run all**.
3. O notebook baixa `SP_setores_CD2022.tar.gz` do release `data-v1`, extrai o `.gpkg`, executa o script do projeto `src/data/prepare_ibge.py` e recalcula as principais métricas de forma independente.
4. Compare a saída com a tabela abaixo.

### Entrada
- Arquivo: `SP_setores_CD2022.tar.gz` (release `data-v1`).
- SHA-256 do TAR: `80134794eed52e47650bb2fd65f19ad294eacd130b22879a2e432b5a7f35173c`.
- O arquivo bruto não fica no repositório.

### Resultados
| Métrica | Resultado |
|---|---|
| Linhas da camada estadual | 103.620 |
| Setores em São Paulo (`CD_MUN == 3550308`) | 27.301 |
| População residente total (`v0001`) | 11.451.999 |
| Setores com zero registrado em `v0001` | 412 |
| Geometrias vazias | 0 |
| Geometrias inválidas | 3 (todas `Ring Self-intersection`) |
| Geometrias reparadas | nenhuma (`geometry_repaired: false`) |

O relatório do script (Passo 3a) e o cálculo independente (Passo 4) deram os mesmos valores, e as cinco comparações do Passo 5a mostram `OK`.

### Arquivos nesta pasta
- `00_README_ibge_prepare_and_audit.md`: este arquivo.
- `audit.json`: resultado do cálculo independente (Passo 5b).
- `ibge_sectors_sao_paulo_report.json`: relatório gravado pelo script do projeto (Passo 3a).

### Limites
- O notebook audita e relata; não repara geometrias.
- A divisão dos zeros em categorias e a verificação de consistência de domicílios vêm da execução local e não são recalculadas no notebook.
- Os resultados se referem a esta versão do arquivo (Censo 2022, São Paulo).
