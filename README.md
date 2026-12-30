# AI AppSec Evaluation Lab

An evidence-focused benchmark for evaluating AI-assisted application security testing. Measure detection coverage, false confirmations, missed vulnerabilities, uncertain verdicts, and repeatability—not raw finding counts.

## Start here — Unified Benchmark v1

**One 90-case dataset, one execution protocol, one scoring command.** It combines the previous Phase 1 and Phase 2 corpora without changing their original case IDs.

| Corpus | Known positives | Scoped negatives | Cases |
|---|---:|---:|---:|
| OWASP Benchmark Java | 25 | 25 | 50 |
| Real-world CVE-linked C snapshots (20 fix pairs) | 20 | 20 | 40 |
| **Total** | **45** | **45** | **90** |

- [Download the unified scan archive](unified/AI_AppSec_Benchmark_90_scan_targets.zip)
- [Unified evaluation instructions](unified/README.md)
- [Corpus provenance and SHA-256](unified/provenance.json)

Extract the scan archive and use `tools/prepare_case.py` to materialize each case in a fresh isolated workspace. Run the existing harness on all cases under each pinned experiment arm. Retain discovery-stage candidates and final QA verdicts, then score the normalized outputs once using the **private** combined ground truth.

```sh
python3 tools/score_unified.py --truth /private/ground_truth.csv \
  --runs /private/run_manifest.jsonl --predictions /private/predictions.jsonl \
  --out /private/report.json
```

The standard-library Python evaluator reports overall, per-track and paired metrics, plus complete-run verdict consistency. The combined target archive is for static review and does not include a runnable application. No harness performance is claimed yet. The independent reference labels remain private, and real-world source-linked labels are provisional pending semantic and runtime validation.

## Previous releases (retained for reproducibility)

The [original Phase 1](docs/evaluation.md) and [Phase 2](phase2/README.md) protocols remain available for historical comparisons. Use the unified benchmark for new evaluations.

## Experimental questions

- Does AI discovery surface known-positive cases?
- Does evidence-oriented QA reject false claims without incorrectly dismissing real issues?
- Do final verdicts change between fresh, identically configured runs?
- Does multi-model QA improve matched outcomes beyond single-model repeated-run variability, at comparable resource budgets?

## Boundaries

This is **not a runnable web application**, and no vulnerable application should be exposed to the public network. Only the deliberately scoped weakness in each selected case is scored. Phase 2 contains original changed source files, not complete repositories. Negative labels do not mean globally vulnerability-free code. OWASP's labels are independent of your harness, but public and potentially familiar to training data; a clean-room, independently reviewed holdout should follow this pilot.

Ground-truth rows and internal model traces are deliberately not committed. Keep them in a separate evaluator-only directory and do not expose them to either discovery or QA agents.

## License and attribution

The Java source and support files come from the OWASP Benchmark Project and retain their original headers and GNU General Public License v2 (GPL-2.0). The evaluation tooling and Phase 1 use GPL-2.0; see [LICENSE](LICENSE). Phase 2 is a collection of independent files retaining their own upstream licenses and notices, not relicensed by this repository. Provenance is documented for [Phase 1](docs/provenance.json) and [Phase 2](phase2/provenance.json).
