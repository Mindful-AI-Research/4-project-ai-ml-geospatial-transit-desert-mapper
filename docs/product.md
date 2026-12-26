# Product: FabiWay

Portuguese mirror: [`product.pt-BR.md`](product.pt-BR.md). Proposal for the app layer on top of the São Paulo Transit Desert Mapper analysis. No market validation exists; nothing below is a result.

## Problem

People deciding where to live, work or advocate for service have no easy way to see how far each part of São Paulo is from scheduled bus service, and the usual answer ("the stop is 500 m away") hides what a straight line leaves out.

## Users (fictional personas, no real people)

| Persona | Need | What the prototype gives today |
|---|---|---|
| Student or researcher | Reproducible, documented numbers | Pipeline, audit, provenance, methodology |
| Community or public-interest group | A map and two clear rankings to discuss | Offline map; rankings once parameters are approved |
| Teacher or reviewer | Evidence of rigour | Approval gate, tests (129 passed, 2026-12-18), governance notes |

Whether these personas match real users: Desconhecido nos materiais fornecidos. Needed: interviews or feedback, not yet planned.

## Value proposition

Honest numbers: results appear only with parameters the author approved; every limit is on screen; no combined score hides trade-offs.

## Scope of the prototype (today)

The app is now a separate repository, [FabiWay](https://github.com/Mindful-AI-Research/5-project-ai-ml-geospatial-FabiWay-app): a Streamlit app (English default, Portuguese mirror) that reads the `app-bundle` output: status of parameters, method, data audit, rankings, a link to the offline map, governance. It computes nothing and calls no external service.

## Not in scope

Route planning, real-time arrivals, accounts, personal data, payments, safety or accessibility ratings, anything described as validated by users.

## Next product steps (proposal)

1. Author approves or changes the pending parameters. 2. Run the pipeline on the Mac and review the outputs by hand. 3. Decide the first public view (map + two rankings with notices). 4. Collect feedback from a few real readers before any claim of usefulness.
