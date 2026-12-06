# Lab 7 · Remember · a 10-minute guide for managers

**Concepts covered:** 38 Explicit memory · 20 Extraction · 42 Validate before saving · 21 Conflicts · 37 Async writes · 36 Consolidation
**You need:** the playground link. No key needed.

## Why this matters to you
Asha pasted her card number in the chat: it is **never stored**. Her new phone number **supersedes** the old one rather than overwriting it. Memory is written in the background so she never waits.

## 1 · Extract and validate (4 min) · concepts 20, 42
Open **💾 7 · Remember** and click **Remember today's chat**: what was saved and why the rest wasn't.

## 2 · Conflicts (2 min) · concept 21
Read the log: the old phone number is superseded, with a date.

## 3 · Workers and locks (4 min) · concepts 37, 36
Set workers to 18: the queue grows forever. Untick **Per-user lock**: the same memory is saved twice.

> **Takeaway:** check every memory before it's stored, sensitive data first, and never let memory slow a reply.

## Questions to take back to your team
1. What must an agent never remember about a customer?
2. What happens when a customer says 'forget that'?
3. Could a background job ever delay a reply?
