# Lab 0 · From System Design to agents · a 10-minute guide for managers

**You need:** the playground link. No key needed.

## Why this matters to you
Last track's HelpDesk answers questions. An agent **does the work**: Asha's duplicate PowerCo payment is disputed, she gets a text, and the reply cites the policy. Money moves, so a mistake is a wrong *action*, not a wrong answer.

## 1 · Answer it vs do it (4 min)
Open **🌉 0 · From System Design to agents** and click **Answer it vs do it**. One model call and 2.6 s against 6 calls, 7 tool calls and about 9 s, for about 3.4¢.

## 2 · How many at once (3 min)
300,000 agent tasks a day peak at 10.4 a second; at 9 s each that's about **94 runs in flight**, each partway through changing the world.

## 3 · The journey (3 min)
Read Asha's task in order, with the lab that teaches each part.

> **Takeaway:** every agent action needs the safety a payment system has: checks before it runs, and no double actions on retry.

## Questions to take back to your team
1. Which of our requests need something *done*, not just answered?
2. What is the worst wrong action an agent could take for us?
3. What happens to a task that's half done when a server restarts?
