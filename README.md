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

## Earlier releases

The [OWASP Java subset](docs/evaluation.md) and [CVE-linked subset](phase2/README.md) are retained for reproducibility. The unified dataset is the recommended starting point.

## License and attribution

The Java source and support files come from the OWASP Benchmark Project and retain their original headers and GNU General Public License v2 (GPL-2.0). The evaluation tooling and Java subset use GPL-2.0; see [LICENSE](LICENSE). The CVE-linked subset is a collection of independent third-party files retaining their own upstream licenses and notices, not relicensed by this repository. See [OWASP provenance](docs/provenance.json), [CVE-linked provenance](phase2/provenance.json), and [unified provenance](unified/provenance.json). Never deploy intentionally vulnerable source in a public environment.
