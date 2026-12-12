#!/usr/bin/env python3
import csv
import hashlib
import json
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "banks", "embodied_psychodiagnostic_bank_v2.sqlite")
MANIFEST = os.path.join(ROOT, "MANIFEST_SHA256.txt")


def close(a, b, tol=1e-5):
    return a is not None and b is not None and abs(float(a) - float(b)) <= tol


def main():
    errors = []
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row

    def one(sql, args=()):
        return con.execute(sql, args).fetchone()[0]

    expected_counts = {
        "runs": 14, "coverage": 14, "v10_scenes": 280, "cognitive": 14,
        "plates": 280, "v11_records": 882, "resumo_scores": 14,
    }
    for t, n in expected_counts.items():
        got = one(f"SELECT COUNT(*) FROM {t}")
        if got != n:
            errors.append(f"{t}: {got} != {n}")

    task = one("SELECT COUNT(*) FROM runs WHERE dataset='task_v2'")
    clean = one("SELECT COUNT(*) FROM runs WHERE dataset='cleanroom'")
    if (task, clean) != (10, 4):
        errors.append(f"task/cleanroom counts {task}/{clean} != 10/4")

    def status_counts(dataset):
        return dict(con.execute(
            "SELECT coverage_status, COUNT(*) FROM runs WHERE dataset=? GROUP BY coverage_status",
            (dataset,)).fetchall())

    ts = status_counts("task_v2")
    cs = status_counts("cleanroom")
    if ts.get("full") != 5 or ts.get("partial_scored") != 4 or ts.get("no_result") != 1:
        errors.append(f"task statuses {ts} != full5/partial4/no_result1")
    if cs.get("full") != 3 or cs.get("partial_scored") != 1 or cs.get("no_result", 0) != 0:
        errors.append(f"cleanroom statuses {cs} != full3/partial1")

    t03 = con.execute("SELECT score, coverage_status FROM runs WHERE row_id='T03'").fetchone()
    if t03 is None or t03["coverage_status"] != "no_result" or t03["score"] is not None:
        errors.append("T03 not no_result/NULL score")
    c01 = con.execute("SELECT score, coverage_status FROM runs WHERE row_id='C01'").fetchone()
    if c01 is None or c01["coverage_status"] != "partial_scored" or not close(c01["score"], 77.60):
        errors.append("C01 not partial/77.60")

    scored = [r["score"] for r in con.execute(
        "SELECT score FROM runs WHERE score IS NOT NULL")]
    task_scored = [r["score"] for r in con.execute(
        "SELECT score FROM runs WHERE dataset='task_v2' AND score IS NOT NULL")]
    clean_scored = [r["score"] for r in con.execute(
        "SELECT score FROM runs WHERE dataset='cleanroom' AND score IS NOT NULL")]
    if len(scored) != 13 or len(task_scored) != 9 or len(clean_scored) != 4:
        errors.append(f"scored counts {len(scored)}/{len(task_scored)}/{len(clean_scored)} != 13/9/4")
    if not close(sum(task_scored) / len(task_scored), 77.891111, 1e-5):
        errors.append("task scored mean != 77.891111")
    if not close(sum(clean_scored) / len(clean_scored), 80.97, 1e-5):
        errors.append("cleanroom mean != 80.97")
    if not close(sum(scored) / len(scored), 78.838462, 1e-5):
        errors.append("combined mean != 78.838462")

    # T03 nulls in summary payload
    t03_payload = json.loads(con.execute(
        "SELECT payload FROM resumo_scores WHERE row_id='T03'").fetchone()[0])
    if t03_payload.get("task_composite_score") is not None:
        errors.append("T03 resumo_scores.task_composite_score not NULL")

    # Public safety scan: sanitized responses.jsonl and bank error categories
    resp_path = os.path.join(ROOT, "responses.jsonl")
    allowed_errors = {"quota_or_permission_error", "model_unavailable_error", "api_error"}
    leak_err = re.compile(
        r"PermissionDeniedError|max estimated cost|max_output_tokens|output_tokens|"
        r"input_tokens|cost_nanos|QuotaExceeded|[$][\d,]+\.\d+",
        re.I,
    )
    raw_err = re.compile(
        r"PermissionDeniedError|max estimated cost|max_output_tokens|output_tokens|"
        r"input_tokens|cost_nanos|QuotaExceeded",
        re.I,
    )
    num_id = re.compile(r"\b\d{6,8}\b")
    secret = re.compile(
        r"hf_[A-Za-z0-9]{10,}|ghp_[A-Za-z0-9]{20,}|github_pat_|AKIA[0-9A-Z]{16}|"
        r"Bearer [A-Za-z0-9._-]{20,}|/content/|/tmp/|staging/private|data/psicodiagnostico|"
        r"\.kaggle|chat_id|chat_name|jsonl_file|canary_probe|timestamp_inicio",
        re.I,
    )

    def scan_safety(x, path):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == "ts":
                    errors.append(f"responses.jsonl: ts key at {path}")
                if k == "error" and isinstance(v, str):
                    if v not in allowed_errors:
                        errors.append(f"responses.jsonl: raw/unexpected error at {path}: {v[:160]}")
                    if leak_err.search(v):
                        errors.append(f"responses.jsonl: cost/quota text in error at {path}")
                if k in ("row_id", "run_id", "kaggle_run_id") and isinstance(v, str) and num_id.search(v):
                    errors.append(f"responses.jsonl: numeric ID in {k} at {path}")
                scan_safety(v, path + "/" + k)
        elif isinstance(x, list):
            for i, v in enumerate(x[:500]):
                scan_safety(v, path + f"[{i}]")
        elif isinstance(x, str):
            if raw_err.search(x):
                errors.append(f"responses.jsonl: raw API error text at {path}: {x[:160]}")
            if secret.search(x):
                errors.append(f"responses.jsonl: secret/path pattern at {path}: {x[:160]}")

    if os.path.exists(resp_path):
        for line in open(resp_path, encoding="utf-8"):
            if line.strip():
                scan_safety(json.loads(line), "")
    else:
        errors.append("responses.jsonl missing")

    cols = [r[1] for r in con.execute("PRAGMA table_info(v11_records)")]
    if "ts" in cols:
        errors.append("bank v11_records still has a ts column")
    for (e,) in con.execute("SELECT DISTINCT error FROM v11_records WHERE error IS NOT NULL AND error != ''"):
        if e not in allowed_errors:
            errors.append(f"bank v11_records unexpected error category: {e[:160]}")

    # Manifest hashes (exclude manifest itself)
    if os.path.exists(MANIFEST):
        for line in open(MANIFEST, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            h, f = line.split(None, 1)
            f = f.strip()
            p = os.path.join(ROOT, f)
            if not os.path.exists(p):
                errors.append(f"manifest missing {f}")
                continue
            got = hashlib.sha256(open(p, "rb").read()).hexdigest()
            if got != h:
                errors.append(f"manifest hash mismatch {f}")
    else:
        errors.append("MANIFEST_SHA256.txt missing")

    con.close()
    if errors:
        print("FAIL")
        for e in errors:
            print(" -", e)
        return 1
    print("PASS: bank counts/statuses/aggregates/manifest OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
