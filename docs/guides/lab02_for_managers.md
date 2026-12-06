# Lab 2 · Use tools · a 10-minute guide for managers

**Concepts covered:** 1 Tool calling · 3 Tool design · 30 Validation · 8 Fallback for bad output · 2 Tool workflows
**You need:** the playground link. No key needed.

## Why this matters to you
The model never touches the bank's systems: it asks, your code checks and acts. At 10:20 the agent asked to dispute the **wrong payment** and a code check stopped it; the SMS timed out and a retry with the same key meant Asha got **one** text, not two.

## 1 · Tool design (3 min) · concept 3
Open **🔧 2 · Use tools**: vague tool names get 2 of 10 picks right, clear ones 10 of 10.

## 2 · Checks before anything runs (4 min) · concept 30
Edit the JSON (try `CUST-9999`) and click **Validate**: schema, authorisation, business rules, key.

## 3 · Retries (3 min) · concept 2
Untick **Same idempotency key on retry**: Asha gets two texts.

> **Takeaway:** every side effect needs a check before it runs and a key that makes a retry safe.

## Questions to take back to your team
1. Which agent actions can't be undone, and what checks them?
2. Does every payment, message and ticket carry an idempotency key?
3. What does the customer see when the model's output is broken?
