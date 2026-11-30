# Speaking script (printed, private)

Portuguese version: [`oral-script.pt-BR.md`](oral-script.pt-BR.md). This is the same text as the 💡 Insight panel of the presentation, to print and keep beside you as a backup: in the HTML the panel shows in the same window, so an audience sees it if you share the screen. Estimated total: about 15 min 30 s (if you run over, shorten slides 3 and 13). Acronyms appear with their meaning in parentheses; out loud, read the explanation only the first time.

## 1. The problem (~0:45)

I will start with a sentence we hear a lot: “the stop is only five hundred meters away”. On a map, that sounds close. On the street, it may be a steep hill, a missing sidewalk, a busy avenue that is hard to cross.

This is FabiWay (the name of the app prototype; the technical project is called São Paulo Transit Desert Mapper). It asks two things together: who is far from bus service with a schedule, and how many people live there.

“Transit desert” (a region where access to public transport is low) is a working term. When I talk about a neighborhood I will say “low access”, never “bad neighborhood”.

One warning: everything I show is an analytical result from open data. It does not measure service quality and does not replace a field visit.

## 2. Purpose and questions (~1:15)

In two sentences: for each census sector of São Paulo (the small area into which the Census organizes its count of residents), the project shows how far it is from bus stops with scheduled service and how many people live there.

The problem is that low access is usually told in one sentence, “it is 500 meters away”, which hides how many people are affected and what the map leaves out, such as slopes, sidewalks and crossings.

Here are the seven questions the professor asked, numbered the way he wrote them. Each one has a status: verified, external research to confirm, or pending. Each points to the slide where I answer it. I am direct on purpose: some I already answer, some I only researched, and some still depend on my decisions.

## 3. Who and why different (~1:00)

Three kinds of readers: students and researchers, community groups and reviewers. But note that these are personas, that is, imagined profiles. I have not interviewed real people, so I do not claim demand exists. That is unknown in the materials I have.

What is different is the method. A parameter, such as the distance I treat as “close”, enters the calculation only if I approve it. Nothing is guessed silently.

And there are two rankings (ordered lists), never a single score: one shows who has the worst access, the other shows where the most estimated people are affected. A single score would hide choices behind invisible weights.

## 4. Why these areas (Q1) (~1:00)

Question 1: why these areas? The analysis covers the whole municipality, urban and rural. Inside it I open two case studies, which are closer looks at two areas.

Grajaú is the main area: it is peripheral and has a CPTM (Companhia Paulista de Trens Metropolitanos, the state commuter-rail company) train station on Line 9-Esmeralda, so the questions about trains and about time to the stations make sense there. Parelheiros is the contrast: also peripheral, but with no train station, and a rail extension is only under study.

These are proposals. The criteria are periphery, population, few scheduled stops, rail presence and available data. They still have to be checked on the data, and none has an approved threshold. I confirm the areas after that check.

## 5. Data (~1:00)

Three sources. The first is the 2022 Census from IBGE (Brazilian Institute of Geography and Statistics, the agency that runs the Census), which gives the population of each sector in the column v0001 (the IBGE column called “Total de pessoas”, the number of residents of the sector) and the shape of the sectors. The second is the GTFS (General Transit Feed Specification, the open format in which transit agencies publish stops, lines and scheduled times) from SPTrans (São Paulo Transporte, the city company that manages the buses), which says where the stops are and when buses run. The third is GeoSampa (the São Paulo City Hall portal for maps and geographic data), which I use only as context, for districts and stations.

I say the open points out loud, because that builds trust: the official IBGE total with its version and date, the date and completeness of the bus feed, and the licences still need to be confirmed. The Census and the feed have different dates.

About question 2, the population of a neighborhood: the IBGE file has NM_BAIRRO and NM_DIST (columns of the IBGE file with the neighborhood name and the district name), but I have not yet checked that they are filled and match the areas I chose. That is why this answer is pending.

## 6. Method (~1:15)

The method has four moves. First, I place sectors and stops in a coordinate system in meters, EPSG:31983 (a code for a coordinate system in meters, SIRGAS 2000 / UTM zone 23 South, which covers the São Paulo region), because measuring distance in degrees of latitude and longitude does not give reliable results.

Second, result A: is the sector’s representative point (a point inside the area that stands for it) within the approved distance of an eligible stop? The answer can be yes, no or undetermined.

Third, result B: what fraction of the sector’s area lies inside the distance circles drawn around the stops (called buffers), without counting twice where circles overlap.

Fourth, the rankings, only for sectors with population above zero. Note that straight-line distance is not a walking path, so I show no minutes. The walking speed still needs my approval.

## 7. Decisions (~1:00)

Here I separate what is decided from what is open. Decided: the scope is the whole municipality, population comes first and territorial coverage is the comparison, areas with registered population equal to zero stay as they are, without filling in, and there are two separate rankings.

Open, with no value fixed in the code: the distance limit, with candidates of 400, 500, 800 and 1,000 meters; whether the boundary is inclusive or exclusive; the walking speed, with candidates of 3.6, 4.8 and 5.4 kilometers per hour; the service time window; the uniform-distribution hypothesis for population; the tie-breaking rules; and three sectors with invalid geometry, which will not be repaired without new authorization.

This list is the proof that the code does not guess parameters.

## 8. Evidence (~1:15)

I need to be exact about where the numbers come from. These values came from an earlier run, reported by the AI assistant Claude: 27,301 sectors, a population sum of 11,451,999 people, 412 sectors with registered population equal to zero and 3 with invalid geometry.

I have not yet reproduced this on my own computer. The tests for the new code were written but not yet run, so there are no pass or fail counts.

And there are no rankings yet: they will be computed only after I approve the parameters. I prefer to show this clearly rather than show numbers that look more final than they are.

## 9. Territory sheet (Q2, Q3, Q6) (~1:30)

This is the territory sheet, with questions 2, 3 and 6. Each row has a status label and I will read the label out loud.

Question 2, population: pending. The calculation is to add up the column v0001 (the IBGE column called “Total de pessoas”, the number of residents of the sector) for the sectors of the area, but I have not yet checked the neighborhood and district names in the data. The municipal total, 11,451,999, is here only as context.

Question 3, when the train arrived: in Grajaú, the current station on Line 9-Esmeralda was rebuilt and reopened in April 2008. Before that there was a FEPASA (Ferrovia Paulista S.A., a former state railway company) station, deactivated in December 2001, and the source I read gives two different opening years. In Parelheiros I found no train station.

Question 6, forecast of improvement: in April 2026 the state governor said the concessionaire was finishing studies to extend Line 9 toward Parelheiros. No approval, date or cost was reported. For Grajaú I have not researched yet.

All of this comes from web sources and must be confirmed with CPTM (Companhia Paulista de Trens Metropolitanos, the state commuter-rail company) or the Metro before the final report.

## 10. Benchmark and proposal (Q5, Q7) (~1:30)

Question 5 asks for the time a person needs from the farthest point to Sé, Pinheiros and Barra Funda. I want to be transparent: my method gives straight-line distance, not a real trip with buses, waiting and transfers.

What I can offer is an exploratory benchmark (a reference comparison): the straight-line distance from the farthest point of the area to the nearest stop and to the three stations. Minutes appear only if I approve a walking speed, and even then they are distance divided by speed, not real time. Real time needs a route-calculation program over the GTFS (General Transit Feed Specification, the open format in which transit agencies publish stops, lines and scheduled times), which is the next step.

Question 7, the solution: I present two hypotheses. One is to extend a rail line that already reaches a neighboring neighborhood. The other is to create a bus or micro-bus line that takes the area to the nearest station. I do not claim they would work: the effect is unknown, and the test, which would be to recompute results A and B with hypothetical stops, is not implemented yet.

## 11. Tools (Q4) (~1:00)

Question 4, the tools. The language is Python 3.12. For data and geometry I use pandas (a library for data tables), geopandas (data tables that also hold map shapes), pyogrio (a reader for geographic files), shapely (a library of geometric shapes such as points, lines and areas), scipy (a scientific-computing library, used here to find the nearest stop) and pyyaml (a reader for configuration files).

The interactive map uses MapLibre GL JS (a free library that draws interactive maps in the browser) and is a single HTML file that works offline, loading nothing from third parties. The app, FabiWay, lives in its own repository and is read-only (it is built with Streamlit, a tool that builds web apps in Python): it shows the status, the data audit and the rankings, which appear as “blocked” while decisions are missing. That is not an error, it is the approval gate working.

For quality I use pytest (a tool for automatic tests), ruff (a checker for code errors and style), GitHub Actions (GitHub automation that runs the tests on every code upload) and JupyterLab (a notebook environment that mixes code, text and charts). Everything is written, but not yet run end to end.

## 12. Limits (~1:00)

This is the slide that protects the work, so I will go slowly. A stop is not a service: the GTFS (General Transit Feed Specification, the open format in which transit agencies publish stops, lines and scheduled times) shows scheduled supply, not the bus that actually came. A straight line is not a walking path. The representative point is not where everyone lives. Estimates of people depend on an assumption I have not approved yet. And the Census and the transport feed have different dates.

That is why, when I talk about neighborhoods, I say “low access”, and I never say a neighborhood is “the worst”.

## 13. Governance (~0:45)

About governance and privacy. The data are aggregated by sector, so I handle no personal data. The pipeline (the automatic sequence of steps) is rule-based, and there is no trained artificial-intelligence model. Every run records its inputs and the status of the parameters, nothing is overwritten silently and a person reviews any number before it is published.

I read the LGPD (Lei Geral de Proteção de Dados, Brazil's General Data Protection Law, Law 13,709 of 2018) and the AI Act (the European Union's Artificial Intelligence Regulation) as references for good practice. That is not a statement of legal compliance or market validation, and the status of the Brazilian AI bill was not verified.

## 14. Next steps (~0:45)

The next steps are honest and short. One: run the preparation and the tests on my own computer and record the result. Two: decide each open parameter, with a written reason. Three: run the pipeline and review each output by hand. Four: confirm with the professor the requirements I have not yet verified and confirm the rail sources with CPTM (Companhia Paulista de Trens Metropolitanos, the state commuter-rail company) and the Metro. Five: show the result to real readers before claiming it is useful.

The registered project deadline is 5 December 2026.

## 15. Close (~0:30)

I close with the idea that opened this talk: the map says it is close, the sidewalk disagrees. What this project tries to do is make that disagreement visible, with numbers anyone can check and every limit in plain view.

Thank you. I am glad to take questions, and if one depends on a decision I have not made yet, I will say so clearly.
