# AI AppSec Evaluation Lab

A reproducible, two-phase evidence-focused benchmark for evaluating AI-assisted application security testing. The aim is to measure detection coverage, false confirmations, missed vulnerabilities, uncertain verdicts, and repeatability—not the number of raw findings.

## What's included

- **Phase 1 — 50 static-review targets** selected from OWASP Benchmark Java at pinned commit [86d670ff5ef683a73ba81926c7ba69412e77d364](https://github.com/OWASP-Benchmark/BenchmarkJava/tree/86d670ff5ef683a73ba81926c7ba69412e77d364), with original source and supporting context.
- Phase 1 covers five weakness categories: SQL injection, cross-site scripting, path traversal, OS command injection, and trust-boundary violations.
- **Phase 2 — 40 real-world source-review snapshots** (20 CVE-linked pre-/post-fix pairs across 18 open-source projects). See [Phase 2 instructions](phase2/README.md). Source labels are linked to upstream CVE references and fix commits; semantic review is pending.
- An independent deterministic Python scorer, run templates, and unit tests.
- Corpus provenance and checksums, plus an evaluation protocol.

This is an independent evaluation project, not an official OWASP release or an OWASP endorsement.

## Quick start — Phase 1

1. Clone this repository. Copy **only `dataset/`** into your disposable evaluation workspace.
2. Scan the Java files listed in `dataset/scan_scope.txt`; the helper code and resources are supporting context, not scored targets.
3. Run your direct-model baseline and Hacker → QA workflow three times on identical inputs. Record candidate matches before QA and final decisions after QA. Pin versions and budgets.
4. Independently normalize the results to one matched intended-CWE opportunity per case/run, preserving uncertain states and failed runs.
5. Score outside the harness using the private reference manifest. See [evaluation protocol](docs/evaluation.md) for input format and commands.

```sh
cd tools
python3 -m unittest -v
python3 score.py --truth /path/to/private/ground_truth.csv \
  --runs /path/to/run_manifest.jsonl \
  --predictions /path/to/predictions.jsonl \
  --out /path/to/report.json
```

The scorer is deterministic and uses only the Python standard library. At publication, its four unit tests pass. No AI-harness performance measurement is claimed yet.

## Quick start — Phase 2

Extract [the Phase 2 scan archive](phase2/CVEfixes_Phase2_scan_targets.zip) into an isolated location. Use `phase2/scan_scope.csv` to select one neutral case directory at a time, and run your harness independently on its `source/` directory. Keep paired siblings and all reference labels out of the agent context. Follow [the Phase 2 protocol](phase2/README.md) to score standard metrics and paired discrimination. Report Phase 1 and Phase 2 separately.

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
