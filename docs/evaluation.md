# Evaluation protocol

For the unified 90-case static baseline, follow the [Phase 1 end-to-end evaluation walkthrough](../README.md#phase-1--step-by-step-evaluation-with-ground-truth). This document describes the original 50-case OWASP subset.

## Scoring scope

The dataset contains 50 selected OWASP Benchmark Java cases: 25 labeled vulnerable and 25 labeled non-vulnerable for their intended weakness, across five categories. The evaluator-only manifest is intentionally stored separately to prevent accidental exposure to the models. A qualified evaluator can reference the upstream expected-results manifest at the pinned commit, independently verify the mapping, and prepare a local CSV. No model should have access to that manifest during testing.

This is a static source-review dataset, not a deployable test application. Use local isolated authorized test environments only. Do not use production code or data.

## Ground-truth location

For the original 50-case OWASP subset, the separately distributed `OWASP_Benchmark_50_evaluator_private.zip` contains `ground_truth.csv`. The original 50-case ZIP is not included in this repository. The 50-case labels are also included in the publicly hosted [unified 90-case evaluator bundle](../evaluator/AI_AppSec_Benchmark_90_evaluator_private.zip); use the unified scorer for a full 90-case experiment.

## Ground-truth format

The evaluator requires a CSV with these columns:
`case_id,category,cwe,known_vulnerable,split`.

Use the Java basename as the case ID, the upstream category, the specific intended CWE (e.g. `CWE-89`), lowercase `true` or `false`, and a predeclared `development` or `holdout` split. Extra provenance columns are accepted. Keep the actual labels and split assignments out of the scan tree. For a full-corpus baseline, explicitly use scope `all`. For tuning, isolate a development subset and freeze the held-out targets before comparing models. Similar synthetic code families may occur in both; do not claim independent repository-level generalization from this alone.

## Suggested experiment

Compare detection systems or configurations under matched conditions. Pin model or tool versions, inputs, configuration, permissions and budgets. Run every scoped case in three independent repeats per configuration. If comparing validation methods, freeze the initial candidate inputs where appropriate. Record cost, elapsed time, and reviewer effort. Keep reference data separate from the evaluated system.

## Normalize outcomes locally

One record per matched run/case/CWE. Deduplicate multiple reports of the same issue; preserve unmatched and off-scope findings in a separate human triage log. A negative label covers the specific intended CWE, not every possible flaw in the file.

Run manifest JSONL schema (illustrative only):

```json
{"run_id":"A-r1","arm":"A","scope":"all","repeat":1,"status":"complete","model":"<pinned version>","config_hash":"<hash>","cost_usd":null,"latency_seconds":null}
```

Allowed scopes: `all`, `development`, `holdout`. Status: `complete`, `incomplete`, `failed`. Mark a run complete only after every scoped case was processed. Do not mark partial scans complete. Repeat must be a positive integer.

Prediction JSONL schema (illustrative placeholders, not actual findings):

```json
{"run_id":"A-r1","case_id":"<exact Java basename without .java>","cwe":"<matched CWE>","candidate_detected":true,"verdict":"insufficient_evidence"}
```

Record whether the matching issue was surfaced before validation using `candidate_detected`. Final verdict values: `confirmed`, `ruled_out`, `insufficient_evidence`, `candidate` (unvalidated claim), or `no_finding`. Confirmed/candidate must have been detected; no_finding cannot have been detected. Log evidence IDs, evidence type, prerequisites, and validation rationale separately. Omitting a prediction means no matching finding **only for an explicitly complete run**.

## Score and interpret

```sh
cd tools
python3 score.py --truth /path/to/private/ground_truth.csv \
  --runs /path/to/run_manifest.jsonl \
  --predictions /path/to/predictions.jsonl \
  --out /path/to/report.json
```

The report contains per-run, per-category, and per-case results. Candidate recall and confirmation recall are separate. Confirmed false positives, wrong dismissals, uncertain positives, unvalidated candidates and no-finding positives are counted distinctly. Incomplete runs are excluded from diagnostic rates, but credited zero confirmations in a conservative operational recall lower bound. Flip rates are calculated only for at least three completed repeats when all registered repeats succeed.

This pilot cannot prove zero-day discovery or generalize to business-logic flaws, other languages, dependency CVEs or runtime exploitability. Record counts with rates, report cases rather than treating repeated runs as independent samples, and add novel independently reviewed fixtures before claiming improvements.
