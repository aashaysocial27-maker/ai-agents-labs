# Lab 1 · Understand · a 10-minute guide for managers

**Concepts covered:** 7 Intent classification · 29 Skip the LLM when you can
**You need:** the playground link. No key needed.

## Why this matters to you
Sending every message to the agent costs about **$30,000 a day**; routing each intent to the cheapest path that's good enough costs about **$10,350**, and the average customer waits 3 s instead of 9.

## 1 · Classify a message (3 min) · concept 7
Open **🎯 1 · Understand**, type a message and click **Classify and route**: intent, confidence, and act / confirm / ask.

## 2 · Honest confidence (3 min) · concept 7
Untick **Calibrated**: the classifier claims to be surer than it is. Calibrated, wrong actions fall from 4 to 1 on 48 test messages.

## 3 · Skip the LLM (4 min) · concept 29
Read the route table: balance checks go to plain code (0.1 s, no model). Compare the two daily bills.

> **Takeaway:** the cheapest agent call is the one you don't make.

## Questions to take back to your team
1. What share of our requests could plain code answer?
2. Is our classifier's confidence checked against reality?
3. What does a wrong action cost us compared with one clarifying question?
