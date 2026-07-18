# Workflows

Each workflow is a **fan-out**: one agent per unit of work, running in parallel, each returning a Markdown fragment. They are written to be adapted to any agent runner (a multi-agent orchestrator, a loop over API calls, etc.). The four below feed `assemble_kit.py`.

Convention: every agent is told to write in the target language, to **never invent figures** (missing numbers become `[TO COMPLETE: ...]`), and to cite sources with URLs.

---

## 1. `packages` — one application package per role

For each `{company, title, url}` → an agent produces `pkg-<slug>.md` with:

```
## Why this role for the candidate
## Tailored CV (recap + 4–6 achievement bullets, metrics as [TO COMPLETE])
## Cover letter (200–260 words, sober voice, no flattery)
## What the posting likely asks (application checklist)
## Interview prep (5 likely questions + angle, 2 traps on leaving current job)
```

## 2. `research` — one company dossier per role

For each company → an agent (with web search) produces `research-<slug>.md`:

```
## <Company> at a glance
## 2025–2026 situation (funding / news / dynamics, sourced)
## Leadership & org (founders/CEO, who runs marketing/growth, reporting line)
## Who will likely interview you (plausible panel + what they value)
## How to shine (4–5 things to know + 3 smart questions to ask)
```

## 3. `readiness` — interview readiness per role

For each role → `readiness-<slug>.md`:

```
## Full mock interview (8–10 Q&A with model answers)
## Your first two minutes (opening pitch)
## Detecting a healthy vs toxic culture (questions YOU ask)
## Negotiating comp (realistic band, when/how)
## Dress code (by sector, non-gendered)
## Non-verbal basics
## Day-of logistics (address to confirm, transit, checklist)
```

Hard rules baked into the prompt: dress guidance is framed by **sector formality, never by gender**; never invent an exact office address (mark it "to confirm").

## 4. `verify` — adversarial fact-check (run before shipping)

For each company → an **independent** agent re-establishes ground truth from fresh sources and returns, per risky claim: `CONFIRMED / REFUTED / UNVERIFIABLE` + a `CORRECTION` when the current fact differs. Prepend the result to the top of each `research-<slug>.md`.

This is the step that catches stale/wrong facts (e.g. an ownership change the base research missed). It is cheap insurance and the single highest-leverage part of the pipeline.

---

### Discovery (upstream)

Role discovery (finding the open postings) is left to existing open-source ATS scanners (reverse Greenhouse/Lever/Ashby/Workday scans hit JSON APIs directly, zero LLM tokens). This repo is the **packaging + research + verification** layer that runs after discovery.
