# AI AppSec Evaluation Lab

An application security dataset for benchmarking vulnerability detection in source code. It is intended for static analysis tools, AI-assisted code review systems, research experiments, and human-assisted evaluation.

## Unified Benchmark v1

| Corpus | Positive cases | Scoped negative cases | Total |
|---|---:|---:|---:|
| OWASP Benchmark Java | 25 | 25 | 50 |
| Real-world CVE-linked C snapshots (20 fix pairs) | 20 | 20 | 40 |
| **Total** | **45** | **45** | **90** |

- [Download the unified dataset](unified/AI_AppSec_Benchmark_90_scan_targets.zip)
- [Dataset structure and evaluation instructions](unified/README.md)
- [Provenance and archive checksum](unified/provenance.json)

## Quick start — run all 90 cases

Python 3.9+ and Bash are sufficient for the dataset preparation and scoring tools. The security analysis tool or model-based reviewer is configured separately.

```bash
git clone https://github.com/ausmanki/ai-appsec-evaluation-lab.git
cd ai-appsec-evaluation-lab
unzip unified/AI_AppSec_Benchmark_90_scan_targets.zip -d benchmark
```

Verify the archive checksum against [provenance.json](unified/provenance.json). Save the following as `run_batch.sh` in the repository root. Replace the analysis-command placeholder and any options with the actual command for the system being evaluated. It must accept the isolated source workspace as its final argument and return nonzero when processing fails.

```bash
#!/usr/bin/env bash
set -euo pipefail

analyzer=(/absolute/path/to/analysis-command)
if ! command -v "${analyzer[0]}" >/dev/null; then
  echo "Configure the analysis command first." >&2
  exit 1
fi
run_dir="$(mktemp -d "$PWD/eval-run.XXXXXX")"
mkdir -p "$run_dir/workspaces" "$run_dir/results"
printf 'case_id,status\n' > "$run_dir/status.csv"
failed=0

# Skip the CSV header.
{
  read -r header
  while IFS=, read -r case_id source_directory context_directory; do
    workspace="$run_dir/workspaces/$case_id"
    echo "Evaluating $case_id"

    if python3 tools/prepare_case.py \
      --dataset benchmark --case "$case_id" --out "$workspace" \
      > "$run_dir/results/$case_id.prepare.log" 2>&1; then

      if "${analyzer[@]}" "$workspace" < /dev/null \
        > "$run_dir/results/$case_id.log" 2>&1; then
        printf '%s,success\n' "$case_id" >> "$run_dir/status.csv"
      else
        printf '%s,analysis_failed\n' "$case_id" >> "$run_dir/status.csv"
        failed=$((failed + 1))
      fi
    else
      printf '%s,preparation_failed\n' "$case_id" >> "$run_dir/status.csv"
      failed=$((failed + 1))
    fi
  done
} < benchmark/scan_scope.csv

echo "Results: $run_dir"
echo "Failed cases: $failed"
if (( failed > 0 )); then exit 1; fi
```

Start the entire batch with:

```bash
bash run_batch.sh
```

The loop attempts all 90 cases and stores separate logs and process statuses in a new run directory. Run each case in a fresh analysis session and enforce access restrictions so the analysis process can see only its selected source workspace—not sibling cases, other results, reference labels or external answer lookup. A successful command exit is not proof of completed analysis: review the logs and mark a run complete only when all scoped cases were actually processed.

For repeatability experiments, execute the batch three times under each fixed configuration. Each invocation creates a new run directory.

## Ground truth — evaluator only

The public scan archive intentionally excludes case-level ground truth. The separately distributed evaluator bundles contain:

| Evaluation scope | Private evaluator archive | Reference file |
|---|---|---|
| Unified Dataset 1 (90 cases) | `AI_AppSec_Benchmark_90_evaluator_private.zip` | `ground_truth.csv` |
| Original OWASP Java subset (50 cases) | `OWASP_Benchmark_50_evaluator_private.zip` | `ground_truth.csv` |

Use the **90-case bundle** with the unified dataset and `tools/score_unified.py`. Obtain the matching evaluator bundle separately from the dataset maintainer; it is not available in this public repository. Extract it into an evaluator-only directory and pass the path to its `ground_truth.csv` using the scorer's `--truth` option. Never include these files in the analysis workspace.

The original OWASP subset's labels are derived from the official expected-results manifest at the pinned upstream commit. The real-world subset's labels are source-verified CVE fix associations, pending semantic and runtime validation. The private bundle contains the combined labels, split/pair mapping and detailed provenance. Do not treat negative labels as a claim that a file is universally vulnerability-free.

## Evaluation

The dataset supports measurement of vulnerability detection, false positives and false negatives, precision, recall, uncertainty, repeated-run consistency, and discrimination between vulnerable and fixed code.

Extract the archive and use `tools/prepare_case.py` to create an isolated workspace for each case. Evaluate the cases independently and normalize results to the documented prediction format. The Python standard-library scoring framework accepts a separately maintained reference manifest and produces overall, per-track and paired metrics.

```sh
python3 tools/score_unified.py --truth /path/to/ground_truth.csv \
  --runs /path/to/run_manifest.jsonl --predictions /path/to/predictions.jsonl \
  --out /path/to/report.json
```

The case-level reference labels and pair assignments are intentionally excluded from the public dataset to reduce evaluation leakage. See the [evaluation guide](unified/README.md) for the methodology and source references.

## Dataset boundaries

This is a static source-review corpus, not a runnable application. The negative label refers only to the intended weakness, not an assertion that the code is free of all vulnerabilities. The OWASP labels come from the upstream benchmark; real-world source-linked labels are provisional pending independent semantic and runtime validation. No detection performance or generalization claim is made. Public source may be familiar to models or tools.

## Dataset 2 — planned runtime and business-logic benchmark

A separate runtime evidence-validation corpus is planned. See the [Dataset 2 design specification](dataset2/README.md) for the proposed fixtures, independent evidence oracle, security invariants, ground-truth contract and evaluation metrics. The current 90-case static benchmark remains unchanged; runnable Dataset 2 fixtures have not yet been released.

## Earlier releases

The [OWASP Java subset](docs/evaluation.md) and [CVE-linked subset](phase2/README.md) are retained for reproducibility. The unified dataset is the recommended starting point.

## License and attribution

The Java source and support files come from the OWASP Benchmark Project and retain their original headers and GNU General Public License v2 (GPL-2.0). The evaluation tooling and Java subset use GPL-2.0; see [LICENSE](LICENSE). The CVE-linked subset is a collection of independent third-party files retaining their own upstream licenses and notices, not relicensed by this repository. See [OWASP provenance](docs/provenance.json), [CVE-linked provenance](phase2/provenance.json), and [unified provenance](unified/provenance.json). Never deploy intentionally vulnerable source in a public environment.
