# Task-Family Selection Rubric (Gate 3)

## Required properties for both families

- Genuinely distinct problem structures, not two splits of one benchmark.
- Real-world relevance with objective, verifiable scoring.
- Reproducible inputs and protected confirmatory test instances.
- Strong existing baselines available.
- Sufficient difficulty so baseline is not already near ceiling.
- No leakage into operator discovery/dev data.
- Independent reviewer confirms distinctness and fairness.

## Candidate family examples to evaluate, not preselect

1. Software issue repair: real open-source bug-fix tasks with hidden tests. Risk: contamination; use freshly selected unseen issues and protected tests.
2. Data cleaning/entity resolution: messy real datasets mapped to verified clean outputs. Risk: common-benchmark leakage; use new held-out instances.
3. Scientific workflow optimization: reproduce/optimize a measured pipeline with objective pass and cost metric. Risk: environment variance.

## Selection procedure

1. Propose at least four candidate families with scoring and baselines.
2. Independent reviewers score distinctness, leakage risk, and practicality.
3. Select two families with highest score and lowest leakage risk.
4. Freeze specifications and hashes before operator development and test access.
5. Appoint an independent test administrator for protected instances.

## Disqualifiers

- Same domain or same benchmark variant.
- Manual per-task operator redesign required.
- Private/proprietary data without replication rights.
- No objective scorer.
