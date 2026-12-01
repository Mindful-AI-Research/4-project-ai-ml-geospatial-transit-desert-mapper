# Governance, privacy and responsible-AI notes

Portuguese mirror: [`governance.pt-BR.md`](governance.pt-BR.md). Written 2026-11-23. This is a project governance note, **not legal advice and not a compliance statement**. No legal-compliance or market-validation claim is made.

## 1. Purpose and intended use

| Item | Statement |
|---|---|
| Intended use | Study and communicate differences in scheduled bus access across census sectors of São Paulo, for coursework and public-interest discussion, always with the analytical notice |
| Out of scope | Deciding who receives a service; evaluating individuals, households or neighbourhood residents; real-time operations; route planning for riders; claims about service quality, safety or accessibility; any use that stigmatises areas |
| Notice shown with results | "Analytical result based on open data and on parameters approved by the author. It does not measure service quality and does not replace field assessment." |
| Wording rule | Say "low access" for areas, never labels that blame residents |

## 2. What the system is (and is not)

Verified in the code: a deterministic, rule-based pipeline (distance, buffer union, sorting). It contains **no trained model**. The earlier README badge "ML benchmark in progress" was removed from the new READMEs because no model exists in this package. Any future model would need its own data card, evaluation and review.

## 3. Privacy (LGPD, Lei 13.709/2018)

| Question | Answer from the sources | Limit |
|---|---|---|
| Is personal data processed? | Inputs are IBGE counts per sector (aggregates) and stop locations of a public transport feed. No individual is identified or targeted. Personas used in documents are fictional | The author's reading, not a legal opinion. The text of the law defines personal data as information about an identified or identifiable natural person (art. 5, I) and says anonymised data is not personal data unless anonymisation can be reversed with reasonable effort (arts. 5, XI and 12) |
| Risk of re-identification | Very small sectors with very low counts could in principle be sensitive in other contexts; this project publishes no household-level or address-level data | Not assessed by a specialist. Whether IBGE applied disclosure control to its sector tables: Desconhecido nos materiais fornecidos |
| Retention and sharing | Raw and processed data stay out of Git; only reports and aggregates are versioned | Policy proposal |

Source: [Lei 13.709/2018, Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), consulted 2026-11-23.

## 4. EU AI Act (Regulation (EU) 2024/1689)

The project is a Brazilian academic analysis. The Act is recorded here only as a reference for responsible practice.

| Point | State as read on 2026-11-23 |
|---|---|
| Timeline | The European Parliament approved on 16 June 2026 the "digital omnibus on AI" simplification, moving application of stand-alone high-risk obligations to 2 December 2027 and of embedded ones to 2 August 2028. The text still needed formal Council adoption in that press release; secondary sources report the Council's final approval. Confirm publication in EUR-Lex before relying on any date |
| Classification of this project | No AI model; no decision about natural persons. It is not presented as a high-risk system. If it were ever used to allocate public services or by a public authority, the classification would have to be re-assessed by a qualified person |
| Practices adopted anyway | Transparency about data and limits, human review of any published figure, versioned parameters, audit logs of runs |

Source: [European Parliament press release, June 2026](https://www.europarl.europa.eu/news/en/press-room/20260611IPR45207/ai-act-ep-approves-simplification-measures-and-nudifier-app-ban).

## 5. Brazil: AI bill

PL 2338/2023 (AI legal framework) was approved by the Senate and sent to the Câmara dos Deputados on 17/03/2025; the Senate record shows no later step, and the current status in the Câmara was **not verified** here. Source: [Senado Federal, PL 2338/2023](https://www25.senado.leg.br/web/atividade/materias/-/materia/157233).

## 6. Risk register

| Risk | Where it shows | Mitigation in the package | Residual |
|---|---|---|---|
| Treating a stop as service | README, map, app | notices; GTFS defined as scheduled supply | readers may still over-read |
| Straight line read as a walking route | Distances | "radial" label; minutes blocked without approved speed | real access may be worse |
| Pending parameters silently defaulted | Pipeline | approval gate; blocked steps exit 2 | none if the gate is kept |
| Missing treated as zero | Population | `NaN` preserved; tests | none known |
| Combined score hides trade-offs | Rankings | two separate rankings; test forbids score columns | |
| Invalid geometries dropped or "fixed" silently | Coverage | `NaN` + flag; no repair | 3 sectors lack coverage values |
| Mixed reference dates | Interpretation | documented in README and docs | |
| Over-claiming results | Docs, slides | "Desconhecido nos materiais fornecidos"; no results published | |
| Unverified tool or licence use | Tools | tools evaluation; nothing installed | |

## 7. Human review and auditability

Every run writes a provenance block (stage, UTC time, package versions, git commit if available, SHA-256 of inputs, parameter status). A person must review any figure before it leaves the repository. Outputs are not overwritten without `--overwrite`.

## 8. Open governance items

Threshold and speed justification; IBGE primary total; GTFS date and completeness; licences of GeoSampa and ARTESP; the AI-bill status in the Câmara; specialist review of LGPD reading.
