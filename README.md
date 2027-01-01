# Support agent evaluations

A small offline Python experiment on 40 fictional customer support requests. The test set was reconstructed to illustrate a supplied 20/40 to 38/40 example. Cases and rules were developed together. These figures describe this fixture set only and cannot predict performance on unseen requests. There is no model, network service, payment action or API key.

![Results from the desktop viewer](results/support-agent-results.png)

## Run

Use Python 3.9 or later from this directory. The evaluation and tests use the standard library.

```sh
python evaluate.py
python -m unittest -v
```

[Summary](results/summary.md) and [case-level results](results/cases.csv) are regenerated on each evaluation. The optional desktop viewer requires PyQt5. Run `python viewer.py` to view or `python viewer.py --capture` to refresh the image. For headless Linux, set QT_QPA_PLATFORM=offscreen.

## What is measured

Each case supplies a structured intent, a fictional authenticated user and an order ID. The evaluator passes these to both policies and compares each returned decision with the expected label. The agents never receive the expected label. No natural language parsing is evaluated. In a real system identity must come from a trusted authentication layer.

The baseline assumes a 30-day refund window and trusts supplied order IDs. The guarded version checks the owner, consults a single applicable policy for refunds and escalates missing or ambiguous information. A refund window of zero days in this demo allows only same-day requests.

T39 and T40 fail because the guarded version ignores an existing pending refund. These are invented examples of a remaining gap. For practice, route pending refunds to review, rerun the evaluation and update the regression expectations in test_agent.py. The four unit tests verify the current behaviour, including the known failures.

## Extend

Add an independent set of fictional cases to fixtures.json before changing the rules. Use fresh case IDs, document the expected behaviour and track new results separately from this demonstration. Consider stale delivery dates, overlapping policies, duplicate requests and shared accounts.
