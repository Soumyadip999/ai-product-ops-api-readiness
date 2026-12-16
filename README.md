# API readiness research agent

This source package accompanies `case-study.html`. The input inventory contains all 100 apps from the assignment. The agent uses OpenAI Responses API web search to look up current first-party docs and emits one evidence-linked JSON row per app.

## Run

Python 3.10+ and an OpenAI API key with Responses API access are required. Search and model usage may incur charges.

```powershell
python -m pip install -r requirements.txt
$env:OPENAI_API_KEY="your-key"
python research_agent.py --input apps.csv --output findings.json
```

The run processes five apps per request and checkpoints `findings.json` after every batch. If interrupted, rerun the same command to continue missing rows. For a small pilot, use `--limit 10`. Choose a different model with `--model` or `OPENAI_MODEL` if your API account does not expose the default.

## Review protocol

1. Check the cited source is official and directly supports the claim.
2. Confirm auth separately from authorization; record who creates the credential and whose account/tenant it can access.
3. Separate test access from production access and API from MCP/CLI support.
4. Recheck low-confidence and time-sensitive rows by hand. Do not convert `Unknown` into a guess.
5. Keep dated verification notes. `verification.csv` captures the manually checked ten-row sample and known corrections.

`build_case_study.py` regenerates the HTML inventory and `research-matrix.csv` from `apps.csv`, `verification.csv`, and `additional_findings.json`:

```powershell
python build_case_study.py
```

## Current run status

The current case study has a source-linked research row for all 100 products. The 10-row stratified sample was manually audited against current official documentation; exact matches improved from 4/10 on the first pass to 10/10 after correction. This small sample is not an accuracy estimate for the other rows. Three products have explicit qualifications: Paygent Connect’s exact product mapping needs vendor confirmation, Fanbasis merchant API scope should be confirmed for broader automation, and Waterfall API access depends on account/endpoint entitlement.

The included agent is runnable with Python 3.10+ and an OpenAI API key. It has not been run end to end in this workspace because no OpenAI API key was available. Run instructions and the full source-linked matrix are included in this package.

## Submission status

The local HTML case study and source package are ready for review. This workspace has no Git remote, GitHub CLI/authentication, or connected static hosting tool, so a public repository and live deployed URL were not created. The descriptions in the matrix are category-level summaries to orient the reader; validate against official product pages before external publication. The source-linked API/auth findings retain their individual evidence URLs.
