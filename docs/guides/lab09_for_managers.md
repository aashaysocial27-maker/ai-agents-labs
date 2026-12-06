# Lab 9 · Production · a 10-minute guide for managers

**Concepts covered:** 35 Harness engineering · 13 LangGraph · 33 Agents SDK · 14 Checkpoints · 15 Human in the loop · 43 Pruning
**You need:** the playground link. No key needed.

## Why this matters to you
The harness, not the model, makes the agent reliable. A 1-point eval gain on 200 tasks is noise (±2.5 points). A crash after the SMS, rerun without keys, means **two disputes and two texts**. Disputes above ₹5,000 wait for a person: about **450 a day, 6 reviewers at peak**.

## 1 · Harness ablation (3 min) · concept 35
Open **🏭 9 · Production** and click **Run**: only the full harness finishes the task correctly.

## 2 · Crash and resume (3 min) · concept 14
Read the crash table: resume from a checkpoint, or rerun with keys; never without.

## 3 · A person in the loop (4 min) · concepts 15, 43
Set the amount to ₹7,800 and choose decline. Then read checkpoint storage: 864 GB a month kept, 144 GB pruned.

> **Takeaway:** prove changes with enough eval tasks, checkpoint every step, and key every side effect.

## Questions to take back to your team
1. How many eval tasks back our last 'it's better'?
2. Which side effects could happen twice after a crash?
3. Which actions need a person first, and how many a day?
