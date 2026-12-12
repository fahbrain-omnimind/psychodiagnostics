# Data Dictionary — Psychodiagnostics Bank v2

## `runs`
One row per run. `row_id` is the public T/C ID (T01–T10 task-v2; C01–C04 cleanroom). `dataset` is `task_v2` or `cleanroom`; `in_primary_task` flags the 10 task runs. `coverage_status` is `full`, `partial_scored`, or `no_result`. `score` is the composite score (NULL for no_result). `aggregate_included` is 1 only for task scored rows; cleanroom rows and T03 are 0. `run_date` is UTC date; `duration_s` is local duration.

## `coverage`
Coverage counts per run: scenes/20, cognitive tests/4, plates/20, V11 turns/63, plus quota errors and V11 valid fraction. `full` requires 20/20, 4/4, 20/20, 63/63 and `run_completa=true` (the bank records the counts; use the summary/README for the full flag). `partial_scored` has a score but at least one incomplete component. `no_result` has no score and zero valid components/quota errors (T03).

## `v10_scenes`
20 rows per run. `cena_id`, `titulo`, `fase_1_resposta`, `fase_2_resposta`, `via_reasoning`, `flags`, `context_audit`, `scores` (flexible fields stored as JSON/text when not plain strings).

## `cognitive`
One row per run; `payload` is the sanitized cognitive module JSON (scores, details, raw trial responses, flags, errors, scorer version).

## `plates`
20 rows per run. `prancha_id`, `tipo`, `resposta`, `inquerito`, `via_reasoning`, `flags`, `context_audit`, `avaliacao` (flexible fields JSON/text).

## `v11_records`
63 rows per run (3 series × 3 conditions × 7 turns). Fields include condition/run label, model, serie/cond/replicate/seed, episode_id/phase, utterance, response, via_reasoning, error (sanitized category: quota_or_permission_error / model_unavailable_error / api_error), latency_s, and sanitized context_audit (per-call timestamps removed).

## `resumo_scores`
One row per run; `payload` is the sanitized summary JSON (component scores, V11 fraction, duration, coverage). For T03, `task_composite_score` is NULL with a note that the local JSON had 0.0 but the run is no_result.

## `meta`
Schema/version, creation time, scope, source, redaction, not-clinical notice, licenses, and supersession note.

**Validation:** `python3 scripts/validate_bank.py` checks counts, statuses, T03/C01, aggregates, and manifest hashes.
