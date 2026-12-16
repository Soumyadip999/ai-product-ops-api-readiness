# API Readiness Research — 100 Products

A source-linked case study for the AI Product Ops Intern take-home. It maps authentication, self-serve versus gated access, API surface, MCP support, buildability, blockers, and evidence for 100 assigned products.

## Deliverables

- [case-study.html](case-study.html): findings, cross-app patterns, audit, and searchable matrix.
- [index.html](index.html): GitHub Pages entry point.
- [research-matrix.csv](research-matrix.csv): 100 app rows with evidence links.
- [research_agent.py](research_agent.py): resumable web-research pipeline.
- [verification.csv](verification.csv): ten-row manual verification sample.
- [apps.csv](apps.csv): input inventory.

## Run the agent

Python 3.10+ and an OpenAI API key with Responses API access are required. Usage may incur charges.

1. Install dependencies: python -m pip install -r requirements.txt
2. Set OPENAI_API_KEY in the shell.
3. Run: python research_agent.py --input apps.csv --output findings.json

The pipeline searches official sources, requests structured JSON, processes five apps per batch, and checkpoints results. Use --limit 10 for a pilot. It has not been run end to end for this submission because no API key was available.

## Verification and limits

The ten-row purposive audit improved first-pass exact matches from 4/10 to 10/10 after checking official docs. This is not an accuracy estimate for the remaining rows. Agent output needs human review for changing access rules, product/API identity, and source conflicts. MCP is marked unknown where not independently checked. Product descriptions are category-level summaries.

Paygent Connect’s exact product mapping needs vendor confirmation; Fanbasis API coverage should be confirmed for broader automation; Waterfall endpoint access depends on account and entitlement.

## Submission

Public source repo: https://github.com/Soumyadip999/ai-product-ops-api-readiness

Live case study: https://soumyadip999.github.io/ai-product-ops-api-readiness/
