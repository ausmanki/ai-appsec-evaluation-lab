# Unified AI AppSec Benchmark — v1 (90 cases)

A tool-agnostic source-code dataset for evaluating vulnerability detection, verification, and repeatability across synthetic and real-world cases.

| Source | Positive | Scoped negative | Total |
|---|---:|---:|---:|
| OWASP Benchmark Java | 25 | 25 | 50 |
| Real-world CVE-linked C snapshots (20 pre/post-fix pairs) | 20 | 20 | 40 |
| Total | 45 | 45 | 90 |

The unified archive provides original source and supporting context, plus a neutral scan-scope manifest. Independent reference labels, split and pair mappings, and detailed provenance are published in a separate evaluator-only bundle. The 20-case development and 70-case holdout split preserves the original split assignments and pair membership. If tuning, use the development split first and freeze the holdout settings.

For an end-to-end walkthrough covering download, evaluator-only reference setup, batch execution, normalized outputs and scoring, see [Phase 1 — step-by-step evaluation with ground truth](../README.md#phase-1--step-by-step-evaluation-with-ground-truth).

## Ground-truth file

For this 90-case release, download the [evaluator bundle](../evaluator/AI_AppSec_Benchmark_90_evaluator_private.zip). Extract its `ground_truth.csv` into an evaluator-only directory. The original `OWASP_Benchmark_50_evaluator_private.zip` is only for the 50-case subset and is not compatible with a full unified run. See the [ground-truth location and handling instructions](../README.md#ground-truth--evaluator-only). The unified key is now publicly hosted outside the scan archive. The original 50-case ZIP is still a legacy separate bundle.

## Batch execution

Follow the [full-corpus batch execution example](../README.md#quick-start--run-all-90-cases) to process all 90 cases with a single batch invocation. It creates separate source workspaces, logs and process statuses for each case; the analysis command is configurable. Keep other cases and reference labels inaccessible to the evaluated system.

## Execute the evaluation

1. Download [AI_AppSec_Benchmark_90_scan_targets.zip](AI_AppSec_Benchmark_90_scan_targets.zip) and extract it. Verify its SHA-256 against [provenance.json](provenance.json).
2. Use Python 3.9+ and the neutral `scan_scope.csv` to enumerate case IDs. For each case, create a fresh workspace (outside the corpus) using:

   ```sh
   python3 tools/prepare_case.py --dataset /path/to/extracted-corpus \
     --case CASE_ID --out /path/to/new-workspace
   ```

   Run from the repository root or use the absolute script path. The workspace contains only the selected source and applicable supporting context. Evaluate each case independently. Prevent access to other cases, reference labels and external answer lookup during the evaluation. Do not expose vulnerable code to a public network. Review statically; this corpus is not a runnable app.
3. Evaluate all 90 case workspaces with the selected tool or system under fixed settings. Record initial detections and final verdicts when available. For comparative experiments, use identical input cases, comparable budgets, and at least three independent repeats per configuration. Record versions, configuration, and runtime constraints.
4. Independently match each claim to the intended case/CWE and normalize one prediction per case/run. Preserve explicit ruled-out, insufficient-evidence and unvalidated candidate verdicts. Log unmatched claims separately. A run must not be marked complete unless every scoped case was actually processed. Use [schemas and definitions](../docs/evaluation.md).
5. From the repository root, score all tracks in one command using the separate evaluator reference bundle:

   ```sh
   python3 tools/score_unified.py --truth /private/ground_truth.csv \
     --runs /private/run_manifest.jsonl --predictions /private/predictions.jsonl \
     --out /private/report.json
   ```

The report includes pooled and track-specific candidate and final precision/recall, FP/FN counts, wrong dismissals, insufficient evidence, run completeness, flip rates (at least three complete repeats), and real-world paired discrimination. Compare arm results together with cost, latency and human-review effort. Never infer general accuracy from the pooled score alone.

## Normalize batch results

Create a run manifest and a prediction file in JSON Lines format. These are schema examples only; use actual case IDs, matched CWEs, and observed outcomes. Keep the reference labels inaccessible during analysis.

`run_manifest.jsonl`:

```json
{"run_id":"baseline-1","arm":"system-a","scope":"all","repeat":1,"status":"complete"}
```

Register `complete` only after reviewing all scoped cases; otherwise use `incomplete` or `failed`.

`predictions.jsonl`:

```json
{"run_id":"baseline-1","case_id":"CASE_ID","cwe":"CWE-89","candidate_detected":true,"verdict":"confirmed"}
```

Accepted verdicts: `confirmed`, `ruled_out`, `insufficient_evidence`, `candidate`, and `no_finding`. Normalize matching claims independently; preserve unmatched findings separately. See the [scoring contract](../docs/evaluation.md) for details.

## Evidence and limits

OWASP's published expected results and pinned source are external reference sources independent of the evaluated system. CVE-linked before/after labels are **source-verified but provisional** pending independent semantic and runtime validation; a negative refers only to the intended fixed weakness. Public source IDs, source code and prior public benchmarks could be familiar to models. This is a static pilot; it does not establish runtime exploitability, exhaustive CWE coverage, business-logic/zero-day coverage, or generalization to complete repositories. Preserve upstream licenses and attributions included with each case.
