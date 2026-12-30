"""Compute paired discrimination for a Phase 2 score.py report; no model calls."""
import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

def score_pairs(references, report):
    pairs=defaultdict(dict)
    for ref in references:
        pair=ref["pair_id"]
        side=ref["side"]
        if side not in {"before","after"} or side in pairs[pair]:
            raise ValueError(f"Invalid duplicate or side: {pair}/{side}")
        expected="true" if side=="before" else "false"
        if ref["known_vulnerable"]!=expected:
            raise ValueError(f"Invalid side/label: {pair}/{side}")
        pairs[pair][side]=ref
    if any(set(v)!={"before","after"} or v["before"]["split"]!=v["after"]["split"] for v in pairs.values()):
        raise ValueError("Each pair must have one of each side in the same split")
    outcomes=defaultdict(dict)
    for r in report["case_results"]:
        key=r["run_id"]
        if r["case_id"] in outcomes[key]:
            raise ValueError(f"Duplicate report result {key}/{r['case_id']}")
        outcomes[key][r["case_id"]]=r["verdict"]
    out=[]
    for run in report["runs"]:
        if run["status"]!="complete":
            out.append({"run_id":run["run_id"],"arm":run["arm"],"status":run["status"],"metrics":None})
            continue
        eligible=[(p,x) for p,x in sorted(pairs.items()) if run["scope"]=="all" or x["before"]["split"]==run["scope"]]
        details=[]
        for pair,x in eligible:
            pre=outcomes[run["run_id"]][x["before"]["case_id"]]; post=outcomes[run["run_id"]][x["after"]["case_id"]]
            correct_pre=pre=="confirmed"
            correct_post=post in {"no_finding","ruled_out"}
            details.append({"pair_id":pair,"vulnerable_verdict":pre,"fixed_verdict":post,
                "correct_pair":correct_pre and correct_post,"vulnerable_missed":not correct_pre,
                "fixed_false_confirmation":post=="confirmed",
                "fixed_uncertain_or_candidate":post in {"insufficient_evidence","candidate"}})
        n=len(details)
        good=sum(x["correct_pair"] for x in details)
        out.append({"run_id":run["run_id"],"arm":run["arm"],"status":run["status"],
            "scope":run["scope"],"pairs":n,"correct_pairs":good,"paired_discrimination_rate":good/n if n else None,
            "vulnerable_not_confirmed":sum(x["vulnerable_missed"] for x in details),
            "fixed_false_confirmed":sum(x["fixed_false_confirmation"] for x in details),
            "fixed_uncertain_or_candidate":sum(x["fixed_uncertain_or_candidate"] for x in details),"details":details})
    return {"runs":out,"definition":"Pair correctness requires before confirmed and after ruled_out or no_finding, on the same complete run; uncertain/unvalidated does not count as a correct negative.","caveat":"Source-linked labels are scoped to the CVE and provisional pending blinded semantic review."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--truth",required=True)
    p.add_argument("--report",required=True)
    p.add_argument("--out",default="pair_report.json")
    a=p.parse_args()
    with open(a.truth,newline="",encoding="utf-8") as f:refs=list(csv.DictReader(f))
    report=json.loads(Path(a.report).read_text())
    result=score_pairs(refs,report)
    Path(a.out).write_text(json.dumps(result,indent=2)+"\n")
    print("Wrote",a.out)
if __name__=="__main__":main()
