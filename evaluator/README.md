# Evaluator-only reference bundle

[Download AI_AppSec_Benchmark_90_evaluator_private.zip](AI_AppSec_Benchmark_90_evaluator_private.zip)

This is the matching unified-v1 evaluation bundle for all 90 scan cases (50 OWASP Java, 40 CVE-linked C snapshots). It includes `ground_truth.csv`, scoring tools and tests, provenance, reference CVE records, and schema examples. The filename retains the historical `_private` suffix for compatibility, but the file is now publicly accessible.

**Keep the archive and its extracted contents inaccessible to the system being evaluated.** The scan corpus is separate. Do not give the evaluated system access to the repository root, this directory, the reference mappings, or external answer lookup.

From a cloned repository, run `git pull --ff-only`. On Windows PowerShell, copy the archive to the Downloads folder if another evaluator expects it there:

```powershell
Copy-Item .\evaluator\AI_AppSec_Benchmark_90_evaluator_private.zip "$HOME\Downloads\"
```

Or verify the archive and extract it into an evaluator-only directory. Follow the [unified evaluation instructions](../README.md#phase-1--step-by-step-evaluation-with-ground-truth). Archive SHA-256: `aa374e270df0cd0c703b817f2a0ef15b8c3fa3145b4b067898a0c9fab6c578a6`.

The OWASP labels are from the pinned upstream benchmark; real-world CVE-linked labels are source-verified but provisional pending independent semantic and runtime validation. The benchmark is not a blind or contamination-free test now that the answer key is public. No evaluated-system performance claim is made.
