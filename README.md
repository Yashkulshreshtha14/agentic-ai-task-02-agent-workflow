# Agentic AI Development Internship — Task 02
## Build Agent Workflow

A local, deterministic support-triage routing workflow built from the supplied synthetic practice data. It uses mock tool outputs only; it does not connect to real accounts, APIs, tickets, or production systems.

## What this project does
1. Reads the supplied 24-row practice CSV.
2. Checks that all five required fields are present and non-empty.
3. Checks that role is one of agent, owner, or requester.
4. Routes the case using documented local rules and a mock policy-router output.
5. Writes an output CSV with expected decision, observed decision, status, and match flag.

## Routing rules and assumptions
- password reset + read ticket → allow read
- billing question + change plan → require approval
- unknown request + delete account → deny
- Any unrecognised intent/action combination defaults to deny.
- Role is validated but does not change these three example outcomes.
- Missing/empty required fields and unsupported roles are rejected before routing.

These are assignment-specific mock rules, not a real access-control policy.

## Setup
Requires Python 3.9+; no third-party packages are required.

```bash
python run_workflow.py
python -m unittest discover -s tests -v
```

## Project structure
- data/ — original supplied synthetic inputs and dictionary
- src/agent_workflow.py — routing and validation logic
- run_workflow.py — CSV runner
- tests/ — automated checks
- outputs/ — generated routing results
- validation-results.csv — completed validation template
- evidence/ — test execution evidence

## Validation
The local run processed 24 records and all 24 observed decisions matched the supplied expected decisions. Four automated tests passed.

## Limitations
- Mock tool only; no real ticket read, account changes, approvals, or deletions occur.
- No LLM or external agent framework is used; routing is deterministic and locally reproducible.
- Only the combinations represented in the practice data have explicit rules.
- expected_decision is evaluation data and is not used to choose the observed decision.
