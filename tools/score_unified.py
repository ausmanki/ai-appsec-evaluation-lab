"""One evaluation report for unified-v1, using only Python standard library."""
import argparse
import json
import sys
from pathlib import Path
from collections import defaultdict
from score import read_truth, jsonl, evaluate, summarize, rate
try:
    from score_pairs import score_pairs
except ModuleNotFoundError:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "phase2"))
    from score_pairs import score_pairs

TRACKS = ("synthetic", "real_world")

def unified_score(truth, runs, predictions):
    for ref in truth.values():
        if ref.get("track") not in TRACKS:
            raise ValueError("Invalid or missing track")
        if bool(ref.get("pair_id")) != (ref["track"] == "real_world"):
            raise ValueError("Invalid pair mapping")
    report = evaluate(truth, runs, predictions)
    by_run = defaultdict(list)
    for row in report["case_results"]:
        row["track"] = truth[row["case_id"]]["track"]
        by_run[row["run_id"]].append(row)
    for run in report["runs"]:
        run["by_track"] = {}
        for track in TRACKS:
            refs = [r for r in truth.values() if r["track"] == track and
                    (run["scope"] == "all" or r["split"] == run["scope"])]
            rows = [r for r in by_run[run["run_id"]] if r["track"] == track]
            run["by_track"][track] = {
                "expected_cases": len(refs),
                "expected_positives": sum(r["positive"] for r in refs),
                "metrics": summarize(rows) if run["status"] == "complete" else None}
    for arm in report["arms"]:
        these = [r for r in report["runs"] if (r["arm"], r["scope"]) ==
                 (arm["arm"], arm["scope"])]
        arm["by_track"] = {}
        for track in TRACKS:
            rows = [r for run in these for r in by_run[run["run_id"]] if r["track"] == track]
            denom = sum(r["by_track"][track]["expected_positives"] for r in these)
            metrics = summarize(rows) if rows else None
            flips = arm["flip_cases"]
            flip_count = None if flips is None else sum(truth[c]["track"] == track for c in flips)
            case_count = len({r["case_id"] for r in rows}) if flips is not None else None
            arm["by_track"][track] = {
                "completed_case_metrics": metrics,
                "operational_recall_lower_bound": rate(metrics["confirmed_tp"] if metrics else 0, denom),
                "flip_case_count": flip_count,
                "consistency_denominator": case_count,
                "case_flip_rate": rate(flip_count, case_count) if case_count else None}
    report["paired_discrimination"] = score_pairs(
        [r for r in truth.values() if r["track"] == "real_world"], report)
    report["caveats"].extend([
        "Pooled metrics describe this fixed mixture, not general application security performance; compare both tracks separately.",
        "Real-world source-linked labels are provisional pending independent semantic review; no runtime exploitability validated."
    ])
    return report

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--truth", required=True)
    p.add_argument("--runs", required=True)
    p.add_argument("--predictions", required=True)
    p.add_argument("--out", default="report.json")
    a = p.parse_args()
    report = unified_score(read_truth(a.truth), jsonl(a.runs), jsonl(a.predictions))
    Path(a.out).write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    for run in report["runs"]:
        m = run["metrics"]
        print(run["run_id"], "TP",m["confirmed_tp"],"FP",m["confirmed_fp"],"FN",m["not_confirmed_positive"]) if m else print(run["run_id"], "incomplete; not scored")
    print("Wrote", a.out)

if __name__ == "__main__":
    main()
