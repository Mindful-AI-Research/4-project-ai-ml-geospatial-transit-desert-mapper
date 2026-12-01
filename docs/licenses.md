# Licences and attribution

Portuguese mirror: [`licenses.pt-BR.md`](licenses.pt-BR.md). Written 2026-11-23. This is an inventory, **not a legal assessment**.

## Code and bundled assets

| Item | Licence | Evidence |
|---|---|---|
| This repository's code | MIT | `LICENSE.md` of the repository |
| MapLibre GL JS 5.6.0 (`vendor/maplibre-gl/`) | BSD-3-Clause | `vendor/maplibre-gl/LICENSE.txt`, copied with the files |
| Python dependencies (pandas, numpy, geopandas, pyogrio, shapely, scipy, pyyaml; pytest, ruff) | Permissive licences, as far as I know | Not checked against installed metadata. Run `python -m pip show <package>` after installing and record the result here |

## Data

| Data | Terms | State |
|---|---|---|
| IBGE Census 2022 sector grid | IBGE open data. Exact terms and required citation: Desconhecido nos materiais fornecidos | Pending: read the terms on the IBGE page and record them |
| SPTrans GTFS | Terms of the SPTrans open-data publication: Desconhecido nos materiais fornecidos | Pending. Feed date also unknown |
| GeoSampa layers | Source date and licence: Desconhecido nos materiais fornecidos | Pending |
| ARTESP GTFS | Redistribution permission pending confirmation with ARTESP | Not downloaded; do not redistribute |
| OpenStreetMap extract | ODbL; attribution "OpenStreetMap contributors" | Not downloaded |

## Rules for this repository

Large raw and processed data are not committed. Anything redistributed (for example through a Release) needs its terms recorded here first. The map embeds no basemap and loads no external tiles, so no tile-provider terms apply today.

## Tools mentioned in this project (not installed)

Humanizer (MIT), Matt Pocock skills (MIT), VoiceStudio (AGPL-3.0-only, with separate model terms). See [`tools-evaluation.md`](tools-evaluation.md).
