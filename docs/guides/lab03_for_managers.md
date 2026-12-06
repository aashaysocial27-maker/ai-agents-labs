# Lab 3 · Connect · a 10-minute guide for managers

**Concepts covered:** 9 Web search · 10 External APIs · 31 MCP vs API vs tool call · 11 MCP servers · 12 MCP clients · 32 Agent skills
**You need:** the playground link. No key needed.

## Why this matters to you
Outside text is data, not instructions: one web page tried to give the agent orders. Partner APIs have shared limits. And MCP turns 5 apps × 8 systems = **40 integrations into 13**.

## 1 · Prompt injection (3 min) · concept 9
Open **🔌 3 · Connect** and untick **Wrap results as untrusted data**: the page's instruction reaches the model.

## 2 · Shared limits (3 min) · concept 10
9,000 texts against 50 a second: 6,000 wait at 60 s, all sent by 180 s.

## 3 · Who sees which tools (4 min) · concepts 11, 12, 32
Switch the agent between front desk and disputes: each sees only its allowed tools. Skills load only when needed: 2,207 → 795 tokens a turn.

> **Takeaway:** treat everything from outside as untrusted, and give each agent only the tools it needs.

## Questions to take back to your team
1. Where could outside text reach our model as instructions?
2. Which partner limits are shared across our agents?
3. Which systems will several AI apps need, and who owns their MCP servers?
