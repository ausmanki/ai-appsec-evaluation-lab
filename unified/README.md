# Unified AI AppSec Benchmark — v1 (90 cases)

One corpus, one run protocol, one score report. Use this benchmark instead of downloading or scoring Phase 1 and Phase 2 separately.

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

   Run from the repository root or use the absolute script path. The workspace contains only the selected source and applicable supporting context. Start a fresh model session per case, deny access to other cases, the evaluator bundle, internet lookup, and benchmark docs. Do not expose vulnerable code to a public network. Review statically; this corpus is not a runnable app.
3. Run the existing harness on all 90 case workspaces under a locked configuration. Retain Hacker-stage candidates and QA-stage final verdicts. For an architecture comparison, run a direct single-model baseline, the current single-model Hacker → QA harness, and the multi-model variant under comparable budgets; register three fresh repeats for each, with pinned models, prompts, tool versions and budget. If limited in cost, run the current harness first and register follow-on arms later.
4. Outside the harness, independently match each claim to the intended case/CWE and normalize one prediction per case/run. Preserve explicit ruled-out, insufficient-evidence and unvalidated candidate verdicts. Log unmatched claims separately. A run must not be marked complete unless every scoped case was actually processed. Use [schemas and definitions](../docs/evaluation.md).
5. From the repository root, score all tracks in one command using the private reference bundle:

   ```sh
   python3 tools/score_unified.py --truth /private/ground_truth.csv \
     --runs /private/run_manifest.jsonl --predictions /private/predictions.jsonl \
     --out /private/report.json
   ```

The report includes pooled and track-specific candidate and final precision/recall, FP/FN counts, wrong dismissals, insufficient evidence, run completeness, flip rates (at least three complete repeats), and real-world paired discrimination. Compare arm results together with cost, latency and human-review effort. Never infer general accuracy from the pooled score alone.

## Evidence and limits

OWASP's published expected results and pinned source are independent of harness opinions. CVE-linked before/after labels are **source-verified but provisional** pending independent semantic and runtime validation; a negative refers only to the intended fixed weakness. Public source IDs, source code and prior public benchmarks could be familiar to models. This is a static pilot; it does not establish runtime exploitability, exhaustive CWE coverage, business-logic/zero-day coverage, or generalization to complete repositories. Preserve upstream licenses and attributions included with each case.
