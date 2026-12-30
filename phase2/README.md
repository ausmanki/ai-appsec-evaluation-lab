# Phase 2 — CVE-linked real-world source review

20 historical CVE-linked fixing commits from 18 open-source projects, yielding 40 source-review cases (20 pre-fix, 20 post-fix). The source candidates came from a CVEfixes-derived index and were checked against CVE.org records that reference their exact upstream fix commit. Original changed C files were retrieved at the fixing commit and its single parent. The fixed-side Git blob hashes match the upstream commit.

For a complete 90-case evaluation (including the 40 C snapshots), use the [unified scan archive and publicly downloadable evaluator-only reference](../README.md#ground-truth--evaluator-only). This historical subset complements Phase 1's synthetic Java test cases. The Phase 2 cases are **file-level snapshots**, not full repositories, runnable applications, or exploit tests. The labels are source-verified, but the semantic scope and post-fix correctness still need an independent reviewer before a strong performance claim. Only the scoped CVE is evaluated; patched does not mean globally safe.

## Prepare the input

From repository root:

```sh
mkdir -p /path/to/isolated/phase2-input
unzip phase2/CVEfixes_Phase2_scan_targets.zip -d /path/to/isolated/phase2-input
```

Verify the archive hash against [provenance.json](provenance.json). `scan_scope.csv` maps neutral case IDs to their source directories. The archive includes exact original source bytes, upstream licensing notices, and source-project attribution. There are no target CVE labels, before/after labels, commit mappings, pair assignments, or ground-truth CSV in it.

**Important:** Feed one case's `cases/<id>/source/` at a time, in shuffled order and in a fresh session. Do NOT pass both sibling snapshots together, allow evaluated systems to search the archive, provide this repository or documentation as a retrieval corpus, or permit source/answer lookup. The code and project names remain publicly recognizable, so training contamination cannot be ruled out.

## Execute and score

1. Freeze the tool or model configuration, budget and scope for each comparison. Execute the 40 cases independently; repeat three times. Preserve initial detections and final verdicts, plus evidence type and run completeness.
2. Use one explicit normalized record per matched intended weakness and case. In Phase 2, use the opaque directory ID as `case_id` (not the original basename). A qualified, blinded reviewer first identifies matching claims, then the offline evaluator joins the independent reference. Keep off-scope or unmatched findings for separate triage.
3. Keep the Phase 2 evaluator package outside the evaluated system. The separate unified reference containing the Phase 2 labels is now publicly hosted. Its CSV has the same scorer fields as Phase 1 plus pair and CVE identifiers. Do not give it to the models.
4. Run the existing deterministic scorer on the Phase 2 manifest and predictions; optionally assess pair discrimination:

```sh
python3 tools/score.py --truth /path/to/private/ground_truth.csv \
  --runs /path/to/run_manifest.jsonl \
  --predictions /path/to/predictions.jsonl --out /path/to/phase2_report.json
python3 phase2/score_pairs.py --truth /path/to/private/ground_truth.csv \
  --report /path/to/phase2_report.json --out /path/to/pair_report.json
```

`score_pairs.py` measures whether the evaluated system confirms the pre-fix target issue AND explicitly rules out or does not report the corresponding issue after the fix. An uncertain or unvalidated patched-side verdict does not count as a correct pair. Run-level precision, recall, false positives/negatives and repeated-run verdict flips are still calculated by `tools/score.py`.

Report Phase 1 and Phase 2 scores separately. Do not pool denominators without accounting for their different scopes and selection effects. Before tuning, use the project-grouped development split (5 pairs) and holdout (15 pairs) selected by the evaluator; only the human custodian sees the split. These are not production exploitability or full-repository detection claims.

## Provenance and licensing

The candidate source index is [CVEfixes-derived](https://huggingface.co/datasets/rufimelo/cvefixes-cwe) and cites [CVEfixes](https://github.com/secureIT-project/CVEfixes). Exact CVE references, per-snapshot source URLs and commit identifiers are retained in the separate evaluator package. All redistributed upstream C source files retain their source-project license; upstream licenses and applicable notices are included with each snapshot. This archive is a collection of independent third-party source files, not relicensed under the license of the evaluation tooling.

Never deploy intentionally vulnerable historical code to a public environment.
