# 01 · Data validation and audit

**Notebook:** `notebooks/01_data_validation_and_audit.ipynb`
**Input:** `data/processed/ibge_sectors_sao_paulo_epsg31983.gpkg` (created by `src/data/prepare_ibge.py` from release `data-v1`)
**Result:** 27,301 sectors; sum of `v0001` = 11,451,999; 412 zeros (A=373, B=1, C=32, D=6); 3 invalid geometries, not repaired.

## Speaker notes (oral presentation)

- "Before using any data, we check it. This notebook is that check."
- "We use a map file with 27,301 small areas of São Paulo called census sectors."
- "We found 412 areas with zero people. We did not delete or fill them. We sorted them into four groups."
- "Three shapes were drawn with a crossing line, so they are invalid. We report them and do not fix them in silence."
- "A CRS is the rule that turns map numbers into real places. We use EPSG:31983, which measures in meters and fits São Paulo."

---

# 01 · Validação e auditoria dos dados

**Notebook:** `notebooks/01_data_validation_and_audit.ipynb`
**Entrada:** `data/processed/ibge_sectors_sao_paulo_epsg31983.gpkg` (criado por `src/data/prepare_ibge.py` a partir do release `data-v1`)
**Resultado:** 27.301 setores; soma de `v0001` = 11.451.999; 412 zeros (A=373, B=1, C=32, D=6); 3 geometrias inválidas, não reparadas.

## Falas para a apresentação oral

- "Antes de usar qualquer dado, nós o conferimos. Este notebook é essa conferência."
- "Usamos um arquivo de mapa com 27.301 pequenas áreas de São Paulo, chamadas setores censitários."
- "Achamos 412 áreas com zero pessoas. Não apagamos nem preenchemos. Separamos em quatro grupos."
- "Três desenhos tinham uma linha cruzada, então são inválidos. Nós avisamos e não consertamos em silêncio."
- "CRS é a regra que transforma os números do mapa em lugares de verdade. Usamos o EPSG:31983, que mede em metros e serve bem para São Paulo."
