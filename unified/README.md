# Unified AI AppSec Benchmark — v1 (90 cases)

A tool-agnostic source-code dataset for evaluating vulnerability detection, verification, and repeatability across synthetic and real-world cases.

| Source | Positive | Scoped negative | Total |
|---|---:|---:|---:|
| OWASP Benchmark Java | 25 | 25 | 50 |
| Real-world CVE-linked C snapshots (20 pre/post-fix pairs) | 20 | 20 | 40 |
| Total | 45 | 45 | 90 |

The unified archive provides original source and supporting context, plus a neutral scan-scope manifest. Independent reference labels, split and pair mappings, and detailed provenance are kept in a separate private evaluator bundle. The 20-case development and 70-case holdout split preserves the original split assignments and pair membership. If tuning, use the development split first and freeze the holdout settings.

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
5. From the repository root, score all tracks in one command using the private reference bundle:

   ```sh
   python3 tools/score_unified.py --truth /private/ground_truth.csv \
     --runs /private/run_manifest.jsonl --predictions /private/predictions.jsonl \
     --out /private/report.json
   ```

The report includes pooled and track-specific candidate and final precision/recall, FP/FN counts, wrong dismissals, insufficient evidence, run completeness, flip rates (at least three complete repeats), and real-world paired discrimination. Compare arm results together with cost, latency and human-review effort. Never infer general accuracy from the pooled score alone.

## Evidence and limits

OWASP's published expected results and pinned source are external reference sources independent of the evaluated system. CVE-linked before/after labels are **source-verified but provisional** pending independent semantic and runtime validation; a negative refers only to the intended fixed weakness. Public source IDs, source code and prior public benchmarks could be familiar to models. This is a static pilot; it does not establish runtime exploitability, exhaustive CWE coverage, business-logic/zero-day coverage, or generalization to complete repositories. Preserve upstream licenses and attributions included with each case.
