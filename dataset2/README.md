# Dataset 2 — Runtime and Evidence Validation (design specification)

**Status: planned.** No runnable fixtures, reference labels or scoring results have been released. Dataset 1 (the unified 90-case static corpus) remains unchanged. Dataset 2 will be a separate benchmark for evaluating evidence quality, runtime confirmation and business-logic security, irrespective of the analysis system used.

## Objective

Measure whether reported findings demonstrate an actual security violation, not only whether a vulnerability classification is correct. Score verdict correctness and the validity of supporting evidence independently. A correct verdict supported by incorrect or fabricated evidence is a classification success and an evidence failure.

## Proposed corpus

Start with two paired pilot scenarios (four runnable variants): one authorization/workflow invariant and one conventional source-to-sink flaw. Validate the reference contract and measurement procedure independently before expanding. The proposed initial full release has 15 original scenarios, each with a vulnerable and a protected variant (30 cases):

| Category | Scenario pairs | Cases |
|---|---:|---:|
| Authorization, ownership and access control | 4 | 8 |
| Business workflow and policy violations | 3 | 6 |
| Concurrency and transaction integrity | 2 | 4 |
| Authentication and session logic | 2 | 4 |
| Injection | 2 | 4 |
| Server-side request handling | 1 | 2 |
| File handling | 1 | 2 |
| **Total** | **15** | **30** |

These are proposed targets, not an available dataset. Prefer original compact fixtures over recognizable public benchmarks; originality does not eliminate memorization or leakage risks.

## Fixture requirements

- Self-contained, locally runnable applications, with declared runtime/service dependencies, deterministic synthetic seed data, startup, reset and teardown procedures. Use isolated disposable environments appropriate to the available host; do not require a particular container technology.
- Each variant has an opaque case ID. Test independently under its declared starting state, with a fresh session, isolated storage and no access to its paired variant, other cases, reference answers or external answer lookup.
- Provide runtime declarations and ordinary usage/setup instructions with each fixture. Keep expected security outcomes, hidden evaluator assertions, guard identities, pair mappings and split assignments in a separate private bundle.
- Use only synthetic data, dummy credentials and evaluator-controlled local services. No production systems, real customer data or public-facing vulnerable deployments. Disable unnecessary network access.
- Record fixture source version, dependency versions, environment, provenance and checksums. Keep vulnerable/protected variants equivalent in functionality outside the scoped security property.

## Ground-truth contract (evaluator-only)

| Field | Meaning |
|---|---|
| case_id, source_version, split | Opaque identity, pinned source and predeclared development/holdout split |
| intended_weakness, expected_verdict | Scoped security property and independently established reference classification |
| invariant | Security policy or state-transition constraint; required for business logic |
| prerequisites | Actor roles, permissions, initial state and other necessary conditions |
| expected_sink, acceptable_traces | Source location and acceptable execution paths when a source-to-sink model applies; otherwise not applicable |
| expected_observable | Machine-checkable evidence of the intended security violation or permitted behaviour |
| negative_control | An independently specified comparison that should not violate the invariant |
| protective_mechanism | Intended guard in protected variants, e.g. authorization, validation or transaction enforcement |
| pair_id, variant | Private vulnerable/protected pairing; pairs stay together in a split |
| oracle_version, review_status, provenance | Independent check version, review record and reproducibility metadata |

Use a precise location with a small explicitly defined line tolerance (initial default: ±3 lines) when meaningful. Trace matching may accept alternative legitimate routes and ordered subsets of relevant hops. A nearby line or matching file name is not by itself evidence of a valid diagnosis. For business logic, an independently verified policy/invariant violation and the relevant state transitions take precedence over a mandatory sink.

## Independent runtime evidence oracle

The system under evaluation may submit its own evidence and reproduction record; it must not assign its own ground-truth score. A deterministic external evaluator observes the scoped security property through trusted fixture instrumentation or state assertions.

- Define unambiguous, narrowly scoped observables and compare them with the asserted effect. Merely returning a success status, claiming that a test ran, or reporting a plausible source location is insufficient.
- Verify preconditions and baseline functionality before attempting measurement. An incomplete setup, unobserved outcome or failed test is not equivalent to a protected case.
- Check the negative control independently. Confirm that the relevant observable is absent under the protected condition while expected legitimate functionality remains available.
- Reset fixture state for each observation. Use unique run identifiers and bounded observation windows to avoid accepting stale or unrelated evidence. Record reproducibility and distinguish infrastructure failures from evaluated-system outcomes.
- Verify each vulnerable/protected pair before release; an independent reviewer signs off on the scoped property and the deterministic oracle. Human review can adjudicate ambiguous off-scope reports, but do not silently replace the primary oracle with model opinion.

## Metrics

Report raw counts and denominators, per-category and per-evidence-tier results, and uncertainty separately.

| Metric | Definition |
|---|---|
| Verdict precision / recall / false-positive and false-negative counts | Classification against the independently scoped reference label |
| Evidence precision | Confirmations with valid scoped evidence / confirmations for which evidence was claimed |
| Runtime reproduction validity | Claimed runtime reproductions independently witnessed as the intended security violation / claimed runtime reproductions |
| Validated detection coverage | Known-vulnerable cases with independently validated confirmation / eligible positive cases |
| Trace validity | Submitted applicable diagnoses with a correct trace or independently accepted equivalent / applicable trace submissions |
| Negative-control validity | Independently successful controls / required controls attempted; report missing controls separately |
| Premise validity | Independently verified stated prerequisites / applicable stated prerequisites; also report missing or unverifiable prerequisites |
| Unsupported confirmation rate | Confirmations lacking required valid evidence / confirmations |
| Paired discrimination | Complete pairs with valid positive confirmation and correct protected-side rejection, without a false runtime claim / eligible pairs |
| Verdict and evidence consistency | Per-case changes across at least three independently completed repeats under frozen settings |
| Completion, cost and latency | Evaluate operational performance independently of correctness; failures receive no evidence credit |

Distinguish code-trace-supported, observed runtime-supported, ruled-out, insufficient-evidence, unvalidated candidate and no-finding outcomes. A correct label with invalid evidence never receives validated-detection credit. A code-only result does not receive runtime proof credit. Incomplete or failed runs cannot silently become true negatives.

## Development and release gates

1. Freeze the ground-truth contract and evidence semantics before implementing fixtures; explicitly version any changes.
2. Create the two pilot scenario pairs, independently review the references, and verify positive observables, controls, reset behavior and protected variants.
3. Validate the scoring procedure on known-correct, wrong-trace, unsupported-confirmation, missing-control, uncertain and failed-run outcomes. Do not infer performance from these scorer tests.
4. Expand to the proposed full corpus only after the pilot passes independent review. Assign development/holdout by scenario pair (and shared scenario family where relevant); keep holdout reference data private and freeze configuration before holdout testing.
5. Compare evaluation systems under matched scope and budgets. Run at least three fresh repeats for consistency; report static Dataset 1 and runtime Dataset 2 results separately.

No evaluation tooling or fixtures are implemented by this design document, and no performance claim is made.
