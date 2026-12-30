"""Materialize one isolated review workspace, not an entire benchmark."""
import argparse
import csv
from pathlib import Path
import shutil

def prepare_case(dataset, case_id, out):
    root, out = Path(dataset).resolve(), Path(out).resolve()
    if out.exists() or out.is_relative_to(root):
        raise ValueError("Output must be a new directory outside the dataset")
    with (root/"scan_scope.csv").open(newline="",encoding="utf-8") as f:
        selected = [r for r in csv.DictReader(f) if r["case_id"] == case_id]
    if len(selected) != 1:
        raise ValueError("Unknown or duplicate case ID")
    row = selected[0]
    def source(path):
        p = (root/path).resolve()
        if not p.is_relative_to(root) or not p.is_dir():
            raise ValueError("Invalid scope directory")
        return p
    target = source(row["source_directory"])
    context = source(row["context_directory"]) if row["context_directory"] else None
    if context:
        shutil.copytree(context, out)
        shutil.copytree(target, out, dirs_exist_ok=True)
    else:
        shutil.copytree(target, out)
    for name in ("UPSTREAM_LICENSE.txt","UPSTREAM_NOTICE.txt"):
        p = target.parent/name
        if p.is_file():
            shutil.copy2(p,out/name)
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dataset",required=True)
    p.add_argument("--case",required=True)
    p.add_argument("--out",required=True)
    a=p.parse_args()
    print(prepare_case(a.dataset,a.case,a.out))

if __name__=="__main__":
    main()
