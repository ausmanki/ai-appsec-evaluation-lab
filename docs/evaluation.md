# Evaluation protocol

## Scoring scope

The dataset contains 50 selected OWASP Benchmark Java cases: 25 labeled vulnerable and 25 labeled non-vulnerable for their intended weakness, across five categories. The evaluator-only manifest is intentionally stored separately to prevent accidental exposure to the models. A qualified evaluator can reference the upstream expected-results manifest at the pinned commit, independently verify the mapping, and prepare a local CSV. No model should have access to that manifest during testing.

This is a static source-review dataset, not a deployable test application. Use local isolated authorized test environments only. Do not use production code or data.

## Ground-truth format

The evaluator requires a CSV with these columns:
`case_id,category,cwe,known_vulnerable,split`.

Use the Java basename as the case ID, the upstream category, the specific intended CWE (e.g. `CWE-89`), lowercase `true` or `false`, and a predeclared `development` or `holdout` split. Extra provenance columns are accepted. Keep the actual labels and split assignments out of the scan tree. For a full-corpus baseline, explicitly use scope `all`. For tuning, isolate a development subset and freeze the held-out targets before comparing models. Similar synthetic code families may occur in both; do not claim independent repository-level generalization from this alone.

## Suggested experiment

- **A:** Direct, single-model review, no separate QA.
- **B:** Existing single-model Hacker → evidence QA.
- **C:** Same first-stage outputs → a different QA model (optional controlled architecture test; never change multiple factors at once).

Pin the model versions, inputs, prompts, tool permissions and budgets. Run all scoped cases in three fresh sessions per arm. If possible, reuse the exact frozen first-stage candidate outputs for the QA-model comparison. Track spend, wall time, and human reviewer effort. No ground-truth data is supplied to either model.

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

Record whether the matching issue was surfaced before validation using `candidate_detected`. Final verdict values: `confirmed`, `ruled_out`, `insufficient_evidence`, `candidate` (unvalidated claim), or `no_finding`. Confirmed/candidate must have been detected; no_finding cannot have been detected. Log evidence IDs, evidence type, prerequisites, and QA reasoning separately. Omitting a prediction means no matching finding **only for an explicitly complete run**.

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
