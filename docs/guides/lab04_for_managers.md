# Lab 4 · Loop & plan · a 10-minute guide for managers

**Concepts covered:** 14 Agent loop · 15 ReAct · 16 Planning · 17 Parallel steps · 18 Reflection · 19 Stop conditions
**You need:** the playground link. A Claude key (optional) lets Claude drive.

## Why this matters to you
An agent is a loop, and every turn re-sends the whole prompt: 6 turns cost **3¢ with the prompt cache, 7.5¢ without**. Limits stop a broken loop at **1.1¢ instead of 32¢**.

## 1 · Run the loop (4 min) · concepts 14, 15
Open **🔁 4 · Loop & plan** and click **Run Asha's task**: each turn's thought, tool and result, then the goal check.

## 2 · Switch parts off (4 min) · concepts 18, 17
Untick **Validation**: the wrong payment is disputed. Untick **Reflection**: the reply promises '3 days'. Untick **Parallel lookups**: one second slower.

## 3 · Stop conditions (2 min) · concept 19
Tick **Policy search is down**, then untick **Limits**: 25 turns and 32¢ for a task that still fails.

> **Takeaway:** fewer turns save the most money; limits and a goal check in code keep a broken loop cheap.

## Questions to take back to your team
1. How many turns does our typical task take?
2. Which steps could run at the same time?
3. What stops our agent when a tool is down, and who takes over?
