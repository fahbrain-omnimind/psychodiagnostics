# Migration / Superseded Legacy Banks

**Legacy issue:** the old `embodied_psychodiagnostic_bank.sqlite` (private/legacy) was incomplete for the audited 14-run scope: 5 of the 10 task-v2 run IDs were absent from `benchmark_runs`/`v10_runs`; GLM-5 was stored as COMPLETED/COMPOSITE:0.00 with no no_result/coverage flag; there were no coverage/no_result columns; `rorschach_b_runs` lacked a run_id (and one legacy run had two canonicals per plate group); `module_scores` had 0 V2 rows; `multiaxial_clinical_eval` had 1 row. The 3 cleanroom `swe-2-flash` runs were absent; `swe-2-max` was present but outside the 10-run task list.

**v2 correction:** this bank includes all 10 task-v2 runs (T01–T10) and 4 cleanroom runs (C01–C04), with public row IDs, coverage counts, full/partial/no_result status, NULL score for T03, sanitized responses, and a manifest. It is a normalized bank for the audited scope.

**What to do with old banks:**
- If an old/incomplete bank is public, replace/supersede it with this v2 for the audited scope; do not use the legacy version for validation.
- The legacy full bank (389/124 rows, other models/versions) remains private/superseded for scopes not covered here; v2 is not a full replacement of every historical model/version. If the full legacy bank must be public, it needs a broader audit/redaction and a separate version.
- No public psychodiagnostics repo existed at creation; this repo is the first public bank for this scope. If other public banks/repos are found, map them to v2 or retire them.

**Private mapping:** the row ID ↔ Kaggle run ID/local path/hash mapping is private (not in this repo) for audit/linkage.
