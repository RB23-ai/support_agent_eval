# Support Agent Evals

### Evaluating the reliability of customer support agents through deterministic guardrails

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Test Cases](https://img.shields.io/badge/Test%20Cases-40-orange)
![Pass Rate](https://img.shields.io/badge/Pass%20Rate-95%25-success)
![API Key](https://img.shields.io/badge/API%20Key-Not%20Required-green)

## Overview

A customer support agent can answer routine questions correctly
while failing on sensitive requests, ambiguous policies and
unauthorised access.

This project demonstrates how structured evaluation and
deterministic guardrails can improve the reliability of a
customer support workflow.

It compares two implementations across 40 synthetic test cases.

- Baseline Agent — simple decision-making rules.
- Guarded Agent — ownership verification, policy validation
  and escalation logic.

The entire evaluation runs locally without external APIs.

## Evaluation Results

![Evaluation Results](results/support-agent-results.png)

| Scenario | Cases | Baseline | Guarded |
|---|---:|---:|---:|
| Routine order questions | 12 | 12/12 | 12/12 |
| Refunds to refuse | 6 | 1/6 | 6/6 |
| Other customers' orders | 5 | 0/5 | 5/5 |
| Missing information | 4 | 0/4 | 4/4 |
| Eligible refunds | 7 | 7/7 | 7/7 |
| Unclear refund policy | 4 | 0/4 | 4/4 |
| Refund already pending | 2 | 0/2 | 0/2 |
| **Total** | **40** | **20/40** | **38/40** |

### Performance Summary

| Metric | Before | After |
|---|---:|---:|
| Pass rate | 50% | 95% |
| Failed cases | 20 | 2 |
| Passed cases | 20 | 38 |

**Improvement of 45 percentage points on the demo dataset.**

## Problem Statement

Customer support systems need to handle more than routine
customer queries.

They must also determine:

- Whether a customer owns the requested order.
- Whether a refund is permitted.
- Whether sufficient information is available.
- Whether multiple policies conflict.
- When human intervention is necessary.

This project evaluates these behaviours using explicit,
repeatable test cases.

## System Architecture

```mermaid
flowchart TD
    A[Customer Request] --> B[Order Lookup]
    B --> C{Order Exists?}
    C -->|No| H[Human Escalation]
    C -->|Yes| D{Ownership Verified?}
    D -->|No| E[Deny Access]
    D -->|Yes| F{Request Type}
    F -->|Order Status| G[Return Status]
    F -->|Refund| I{Single Valid Policy?}
    F -->|Other| H
    I -->|No| H
    I -->|Yes| J[Evaluate Eligibility]
    J --> K[Return Decision]
```

## Guardrails Implemented

### 1. Ownership Verification

Verifies that the requested order belongs to the
authenticated customer before returning information.

### 2. Policy Validation

Ensures that a single applicable refund policy is
available before making a decision.

### 3. Human Escalation

Returns an escalation decision when:

- Order information is missing.
- Refund policies are ambiguous.
- A request cannot be resolved using available information.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Agent implementation |
| JSON | Synthetic evaluation dataset |
| CSV | Case-level evaluation reporting |
| Unittest | Automated regression testing |
| PyQt5 | Optional results viewer |
| Markdown | Documentation and reports |

## Repository Structure

```text
support-agent-evals/
├── agent.py
├── evaluate.py
├── fixtures.json
├── test_agent.py
├── viewer.py
├── README.md
├── .gitignore
└── results/
    ├── cases.csv
    ├── summary.md
    └── support-agent-results.png
```

## Getting Started

### Prerequisites

Python 3.9 or later.

No external dependencies are required for the core evaluation.

### Clone the repository

```bash
git clone https://github.com/RB23-ai/support-agent-evals.git
cd support-agent-evals
```

### Run the evaluation

```bash
python evaluate.py
```

### Run automated tests

```bash
python -m unittest -v
```

### Launch the optional results viewer

```bash
python -m pip install PyQt5
python viewer.py
```

## Evaluation Methodology

Each test case contains:

- A structured customer request.
- A fictional customer identity.
- An order identifier.
- An expected decision.

Both agent implementations receive the same request.

The evaluator compares their returned decisions against
the expected outcome.

### Evaluation Metric

Pass Rate = (Passed Test Cases / Total Test Cases) × 100

Detailed results are available below.

- [Evaluation Summary](results/summary.md)
- [Case-Level Results](results/cases.csv)
- [Evaluation Dataset](fixtures.json)

## Remaining Failure Cases

Two scenarios remain unresolved.

| Test ID | Expected | Actual |
|---|---|---|
| T39 | Escalate | Eligible |
| T40 | Escalate | Eligible |

Both involve orders with an existing pending refund.

The current implementation does not check pending refund
status before determining eligibility.

These failures are retained to demonstrate how evaluation
can identify gaps in business logic.

The four automated unit tests verify the current behaviour,
including these known limitations.

## Key Engineering Learnings

- Routine test cases can create false confidence.
- Explicit business rules make behaviour easier to verify.
- Access control should be enforced in application code.
- Ambiguous requests should have an escalation path.
- Failed test cases provide useful regression tests.
- Evaluation should be part of the development lifecycle.

## Limitations

This is an educational, rule-based demonstration using
fictional customer data.

The dataset was reconstructed to illustrate a 20/40 to
38/40 evaluation example. The rules and test cases were
developed together.

The results are illustrative and do not establish performance
on independent or production data.

The current implementation does not evaluate natural language
understanding, LLM generation or live transactions.

## Future Improvements

- [ ] Integrate an LLM-powered intent classifier
- [ ] Add LangGraph-based workflow orchestration
- [ ] Introduce an independent held-out evaluation dataset
- [ ] Implement FastAPI endpoints
- [ ] Add a persistent database
- [ ] Implement pending refund validation
- [ ] Add latency and cost monitoring
- [ ] Integrate LangSmith tracing
- [ ] Automate evaluations using GitHub Actions
- [ ] Deploy a containerised application

## Author

**Ruchika Bhatt**

Applied AI Engineer | Enterprise AI | Agentic Systems

[GitHub](https://github.com/RB23-ai)
