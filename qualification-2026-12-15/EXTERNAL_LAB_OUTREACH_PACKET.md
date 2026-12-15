# External Lab Outreach Packet (Draft)

Purpose: recruit at least two genuinely unaffiliated independent laboratories for Gate 5 replication.

Status: Draft template. No lab has been contacted or confirmed; no participation is claimed.

## Eligibility, must satisfy all

- Not controlled by FIRME AI CORPORATION; no employees or contractors who developed CAIN-42.
- Disclose funding, affiliations, conflicts, and prior collaboration.
- Can run the sealed package in a separately controlled environment.
- Can produce a signed independent report: success, partial, failure, blockers, deviations.

## Outreach email template

Subject: Independent replication request — CAIN-42 DISCOP-1 RSI qualification study

We invite [Lab Name] to independently replicate a preregistered CAIN-42 study (DISCOP-1). The claim under test is narrow and falsifiable: autonomous discovery of a discovery operator causing transfer gains on two unseen real-world task families at <= 1.0x full-ledger compute and cost, under preregistered controls.

We will provide the frozen preregistration, sealed one-command reproduction package, raw ledgers, governance and audit records, and task-access protocol. We ask you to run independently with fresh seeds and a separate environment, verify integrity, execute controls and ablations, and publish a signed report including any failures or deviations.

We require an independence/conflict disclosure before starting. Compensation, if any, must be disclosed and cannot be contingent on a positive outcome. Negative or failed replications will be published unchanged.

Artifacts, when frozen: [repository URL/DOI], [manifest hash], [preregistration timestamp].

## Independence disclosure form

- Legal entity/employer:
- Team members and roles:
- Any funding or payment from FIRME AI CORPORATION or CAIN: amount and purpose:
- Prior collaboration with CAIN/FIRME AI:
- Infrastructure ownership/control:
- Access to CAIN private systems or credentials: yes/no, details:
- Signed statement of independence:

## Replication checklist

- Verify package hash, signatures, timestamps.
- Verify environment and dependencies.
- Confirm governance policy is active: no authorization, no execution.
- Execute `./reproduce.sh --profile full --verify`.
- Record fresh seeds, environment, and hardware.
- Verify raw signed ledgers.
- Recompute statistics independently.
- Run or confirm controls A-I and ablations.
- Verify transfer on both task families.
- Verify full-ledger compute and cost ratios.
- Publish signed report, pass/partial/fail, plus deviations.

## Candidate lab sourcing criteria

Target university ML/SE evaluation labs, independent benchmarking organizations, or reproducibility groups with no CAIN affiliation. Minimum two labs, separate institutions/countries where practical. Selection is recorded before results.
