# AI Agents Labs

Hands-on labs for the **43 AI Agents concepts** in the AI Agents decks: ten Colab notebooks, one per step from
understanding a customer's request to running the agent in production, a capstone that puts them together, and the
**AI Agents Playground**, an app where you switch one harness part off (validation, reflection, limits, the prompt
cache) and watch what breaks.

It's the fourth track:

1. [LLM Concepts labs](https://github.com/aashaysocial27-maker/llm-concepts-labs): what a model does with the text
   it's given.
2. [RAG Concepts labs](https://github.com/aashaysocial27-maker/rag-concepts-labs): how to give it the **right** text.
3. [AI System Design labs](https://github.com/aashaysocial27-maker/ai-system-design-labs): how to serve that to **a
   million chat turns a day**.
4. **AI Agents** (this one): how HelpDesk stops answering and starts **doing**: safely, at 300,000 tasks a day.

| Lab | Step | Concepts | Notebook | Manager guide |
|---|---|---|---|---|
| 0 | From System Design to agents | the bridge: answer it vs do it; 94 runs in flight; the journey | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/00_from_system_design_to_agents.ipynb) | [15 minutes](docs/guides/lab00_for_managers.md) |
| 1 | Understand | 1 Intent classification · 2 Skip the LLM when you can | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/01_understand.ipynb) | [guide](docs/guides/lab01_for_managers.md) |
| 2 | Use tools | 3 Tool calling · 4 Tool design · 5 Tool call validation · 6 Fallback for bad model output · 7 Tool execution workflows | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/02_use_tools.ipynb) | [guide](docs/guides/lab02_for_managers.md) |
| 3 | Connect | 8 Web search · 9 External API integration · 10 MCP vs API vs tool call · 11 MCP servers · 12 MCP clients · 13 Agent skills | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/03_connect.ipynb) | [guide](docs/guides/lab03_for_managers.md) |
| 4 | Loop & plan | 14 The agent loop · 15 ReAct · 16 Planning · 17 Parallel steps · 18 Reflection · 19 Stop conditions | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/04_loop_and_plan.ipynb) | [guide](docs/guides/lab04_for_managers.md) |
| 5 | Context | 20 Context engineering · 21 Short-term memory · 22 Context compaction | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/05_context.ipynb) | [guide](docs/guides/lab05_for_managers.md) |
| 6 | Recall | 23 Long-term memory · 41 Cold start · 22 Retrieval · 26 Time-aware memory · 40 History search | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/06_recall.ipynb) | [guide](docs/guides/lab06_for_managers.md) |
| 7 | Remember | 28 Explicit memory · 20 Extraction · 30 Validate before saving · 21 Conflicts · 32 Async writes · 36 Consolidation | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/07_remember.ipynb) | [guide](docs/guides/lab07_for_managers.md) |
| 8 | Team up | 34 Research / writer split · 35 Orchestrator-worker · 27 Handoffs · 37 A2A protocol | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/08_team_up.ipynb) | [guide](docs/guides/lab08_for_managers.md) |
| 9 | Production | 38 Harness engineering · 39 LangGraph · 40 OpenAI Agents SDK · 41 State and checkpoints · 42 Human in the loop · 43 Checkpoint pruning | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/09_production.ipynb) | [guide](docs/guides/lab09_for_managers.md) |
| 10 | **Capstone** | the Disputes agent end to end: task budget, capacity and cost plan, decision register | [open in Colab](https://colab.research.google.com/github/aashaysocial27-maker/ai-agents-labs/blob/main/notebooks/10_capstone.ipynb) | [reading guide](docs/guides/capstone_for_managers.md) |

Running it for a group? See the [facilitator guide](docs/facilitator_guide.md), the [quick checks](docs/quizzes.md)
([answers](docs/quiz_answers.md)) and the [concept list](docs/concepts.md).

Each notebook has ✏️ exercises with automatic checks (a reference answer steps in if yours isn't right yet, so
**Run all** always works); solved versions are in `notebooks/solutions/`. Every lab runs free with no key.

## The story

**3 December, 10:20.** Asha writes: *"PowerCo took my electricity bill twice. Please sort it out, and text me when
it's done."* ExampleBank's Disputes agent finds two ₹1,200 debits two minutes apart with the same bill reference
(T-5531 and T-5532), confirms the duplicate with PowerCo's own agent over A2A, opens dispute **DR-4471** for the
later one, texts her (**SMS-7781**) and replies citing **POL-12 §3**: refund within 5 working days. About **9 s and
4¢**. Along the way it tries to dispute the wrong payment (validation stops it), the SMS gateway times out (the
retry's idempotency key stops a second text), a web page tries to give it orders (the untrusted wrapper removes it)
and its draft promises "3 days" (reflection fixes it). Each lab explains one part.

## How the tracks link: back-links, not repeats

Students go LLM → RAG → System Design → Agents, so each lab names the earlier concepts it **uses**, and only those:

- A **"⬅ From earlier tracks"** box opens every lab: one line per earlier concept, linked to the LLM, RAG or System
  Design notebook that teaches it. For example, in Lab 4: *Agents 14 uses [LLM 17 · Prompt caching](https://colab.research.google.com/github/aashaysocial27-maker/llm-concepts-labs/blob/main/notebooks/04_model_reads_it.ipynb)*. Nothing is
  taught twice: click to revisit, or skip if you remember.
- Concepts that are new in this track (MCP clients, LangGraph, human in the loop, memory conflicts, explicit memory,
  cold start, the Agents SDK, checkpoint pruning, MCP vs API) have no back-links.
- The playground shows the same box on every tab, and small **LLM n / RAG n / SD n** chips next to numbers that
  rest on an earlier concept.
- [docs/concepts.md](docs/concepts.md) has the whole map: every Agents concept and the earlier concepts it builds on.
- The capstone saves its design to `agent_design.json`.

## What runs

| Choice | Cost | Notes |
|---|---|---|
| Offline policy and simulators | free | A rules-based policy stands in for the model, so the agent's run is the same every time; the bank, PowerCo's agent, the SMS partner and the queues are simulated with the decks' illustrative numbers. |
| Claude Haiku 5.5, Sonnet 5.5, Opus 5.5 | per token | Key: `ANTHROPIC_API_KEY`. In Lab 4 (and the playground's Step 4), Claude itself chooses the tools; the harness still validates, retries and stops. About 3-6¢ a run. |
| OpenAI, Google Gemini, xAI Grok | per token | Keys: `OPENAI_API_KEY`, `GEMINI_API_KEY`, `XAI_API_KEY`, shared with the earlier tracks. |

**Keys:** save them in Colab's 🔑 Secrets under the names above, or don't: when you pick a model without a key, the
notebook asks for it (hidden input) and the playground opens its 🔑 panel. Keys typed in the playground stay in your
browser tab, in memory only. **Cost:** real API calls stop once a Python session has spent $2
(`providers.set_budget(5)` to change it).

## The playground

```python
from agentlab.playground import launch
launch()        # in Colab: a public link you can share while the notebook runs
```

- **🌉 0**: the chatbot vs the agent; runs in flight; Asha's journey.
- **🎯 1 · Understand**: classify any message, calibration on/off, the route table and the daily bill.
- **🔧 2 · Use tools**: tool design, validate any tool call, the fallback ladder, retries with and without keys.
- **🔌 3 · Connect**: prompt injection, the SMS partner's limit, N × M vs N + M, MCP allow-lists, skills.
- **🔁 4 · Loop & plan**: run Asha's task with any harness part off; offline or Claude.
- **🪟 5 · Context**: build the window, put everything in, compaction with and without ids.
- **🔎 6 · Recall**: top memories, the validity filter, cold start, history search.
- **💾 7 · Remember**: extraction, validation, conflicts, workers and locks, consolidation.
- **🤝 8 · Team up**: fact sheet, workers, handoff guardrails, A2A with a slow partner.
- **🏭 9 · Production**: harness ablation, the eval ladder, crash and resume, a person in the loop, pruning.
- **🏁 Capstone**: pick your levers; task budget, daily plan and the decision register.

## Layout

```
agentlab/          one module per step: understand, tooling, connect, agent (the loop, planning, reflection,
                   limits, and run_claude for a real model), context, memory (recall and remember), team,
                   production (eval, graph runner with checkpoints, human in the loop, pruning); world (the bank's
                   tools, PowerCo's agent, the SMS gateway), bridge (Lab 0), capstone, concepts (with the
                   back-links), checks for the exercises, quiz, and the playground
llmlab/, raglab/,  shared with the earlier tracks: keys, models, providers, embeddings, the SD concept list
sdlab/
notebooks/         learner notebooks (with ✏️ TODOs) and solutions/
tools/             build_notebooks.py (notebooks are built from tools/nblabs/), run_notebooks.py
docs/              guides for managers, facilitator guide, quick checks, the concept list
tests/
```

On a laptop: `pip install -r requirements-dev.txt`, then `pytest -q` and `python tools/run_notebooks.py`.

ExampleBank, Asha, PowerCo and every number here are fictional or illustrative. Model prices are from Anthropic's
documentation in December 2026 and change: check https://claude.com/pricing.
