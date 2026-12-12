---
license: cc-by-4.0
language:
  - pt
  - en
tags:
  - psychometrics
  - psychiatric-assessment
  - embodied-ai
  - benchmark
  - agentic-ai
summary: "Public sanitized bank for the Psychodiagnostics-V embodied-agent battery (14 runs: T01-T10 task-v2 + C01-C04 cleanroom)."
---

# Psychodiagnostics — Public Bank v2

Public bank/repository for the Psychodiagnostics-V embodied-agent battery (Kaggle task 409662, v2). This repo contains **data/banks and documentation**, not the private analyses/reports (those remain on the private system/Google Drive).

**Status:** v2.0-2026-12-12b. **Scope:** 10 task-v2 runs (T01–T10) + 4 cleanroom/control runs (C01–C04). This supersedes the legacy incomplete `embodied_psychodiagnostic_bank.sqlite` for the audited 14-run scope; see `MIGRATION_SUPERSEDED.md`.

**What is included**
- `banks/embodied_psychodiagnostic_bank_v2.sqlite` — normalized bank (runs, coverage, V10 scenes, cognitive, plates, V11 records, summary scores).
- `runs_summary.csv` — one row per run (model, organization, dataset, coverage, score, counts, aggregate inclusion, date, duration).
- `responses.jsonl` — response-level records (V10 20 scenes, cognitive details/raw trial responses, 20 plates, 63 V11 records, sanitized metadata/context audit, summary scores).
- `schema.sql`, `DATA_DICTIONARY.md`, `scripts/validate_bank.py`, `MANIFEST_SHA256.txt`.
- `MIGRATION_SUPERSEDED.md` — legacy incomplete bank issues and the v2 corrections.
- `REDACTION.md` — what was removed and the scan result.

**What is not included**
- Private analyses/reports, the private mapping (row ID ↔ Kaggle run ID/local path/hash), raw API responses, full private DBs, trajectories, harness/prompt code, tokens/secrets, internal paths, session/chat IDs, numeric Kaggle run IDs, per-run token/cost counts, canary probes, and exact timestamps.

**Aggregates (descriptive; not clinical proof)**
- Task-v2 scored (5 full + 4 partial): N=9, mean 77.891111, median 82.10, min 63.83, max 84.98. Full-only N=5 mean 82.998; partial-only N=4 mean 71.5075; no-result-as-zero N=10 mean 70.102 (illustrative, not recommended).
- Cleanroom N=4: mean 80.97, median 81.385, min 77.60, max 83.51.
- Combined scored N=13: mean 78.838462, median 81.91, min 63.83, max 84.98.
- T03 (GLM-5) is `no_result` (NULL score); C01 (`swe-2-max`) is partial_scored (77.60, V11 49/63); C02–C04 are full.

**Validate**
```
python3 scripts/validate_bank.py
```
The validator checks counts, statuses, the no_result/partial cases, aggregates, and manifest hashes. Expected: PASS.

**Interpretation**
This is a classification/stimulus-response model/agent study, not human clinical proof, not a diagnosis, and not a validated clinical measure. One run per model, no randomization/parallel forms, coverage differs, and scoring is heuristic/model-judge-based. Scores must not be used for clinical, diagnostic, legal, insurance, or individual decisions. It is a summary/bank extract, not a raw-data reproduction package; exact reproduction may require harness/prompt/scorer versions and DB joins not included.

**License**
- Data/docs/bank: CC BY 4.0 (`DATA_LICENSE.md`).
- Code/scripts: MIT (`LICENSE`).
Attribution: Fabricio da Silva / OmniMind; sources: Kaggle task 409662 v2, Zenodo 10.5281/zenodo.24231383, Kaggle dataset `fabriciodasilva/psicodiagnostico-v-embodied-battery`, `fahbrain-omnimind/omni_worker` (Apache-2.0, evidence-20261104).

**Publication note:** this is the first public psychodiagnostics bank repo created for this scope. If legacy/old banks exist elsewhere, replace/supersede them with this v2 for the audited scope; do not use the legacy incomplete versions for validation.
