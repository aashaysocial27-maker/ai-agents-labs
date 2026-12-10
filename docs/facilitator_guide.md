# Facilitator guide

How to run the AI Agents labs with a group: what to set up, three agendas, what to say at each lab, and where people
get stuck. This is the fourth track, after the [LLM Concepts labs](https://github.com/aashaysocial27-maker/llm-concepts-labs),
the [RAG Concepts labs](https://github.com/aashaysocial27-maker/rag-concepts-labs) and the
[AI System Design labs](https://github.com/aashaysocial27-maker/ai-system-design-labs). People who did those will
recognise the keys, the playground, the spending cap and Asha.

## Who it's for

| Group | Uses | Needs |
|---|---|---|
| **Engineers, architects** | the Colab notebooks (Labs 0-9, then the capstone) | a Google account; Python helps |
| **Managers, product owners, risk** | the playground and the 10-15 minute guides in `docs/guides/` | a browser and the link you share |
| **Mixed rooms** | engineers drive the notebooks; managers follow the same step in the playground | both of the above |

Everything runs free with no key. The agent runs on a **rules-based policy** that stands in for the model, so every
run is the same and every number in the notebooks can be checked. The bank, PowerCo's agent, the SMS partner and the
queues are simulated with the decks' illustrative numbers: they show the direction and size of each effect, not
production measurements. A Claude key lets Claude itself choose the tools in Lab 4 (about 3-6¢ a run); the harness
still validates, retries and stops, so learners see a real model make (and recover from) mistakes.

## The back-link rule

Each lab opens with a **"⬅ From earlier tracks"** box: one line per earlier concept the lab *uses*, linked to the
LLM, RAG or System Design notebook that teaches it. Nothing is re-taught. If someone hasn't done an earlier track,
the link is where they catch up; if they have, the line is the reminder. Concepts new in this track (MCP clients,
MCP vs API, LangGraph, the Agents SDK, human in the loop, explicit memory, memory conflicts, cold start, checkpoint
pruning) have no box.

## Before the day (about 1 hour, a week ahead)

1. **Open Lab 0** in Colab and run it. Note anything your network blocks (GitHub, the API hosts).
2. **Decide on keys:** each participant brings one with a limit set; you lend one per table; or none (the offline
   policy covers every lab).
3. **The spending cap** is $2 a Python session; change it with `providers.set_budget(...)`.
4. **Start the playground** for the managers: run the "See it in the playground" cell of any lab in Colab and share
   the public link.
5. Share `docs/quizzes.md` (answers in `docs/quiz_answers.md`) and `docs/concepts.md`.

## Agendas

### Half day (3½ hours): managers and mixed rooms, in the playground

| Time | What | Notes |
|---|---|---|
| 0:00 | **Lab 0**: answer it vs do it | "Money moves, so mistakes are actions" |
| 0:20 | **Lab 1**: classify and route | $30,000 vs $10,350 a day |
| 0:40 | **Lab 2**: checks before tools run; retries | Untick the key: two texts |
| 1:05 | **Lab 4**: switch harness parts off | The best moment of the day: let them break it |
| 1:35 | Break | |
| 1:50 | **Labs 6-7**: recall and remember | The card number that is never stored |
| 2:20 | **Lab 8**: team up | Max handoffs = 0: the ping-pong |
| 2:45 | **Lab 9**: crash, resume, a person in the loop | Read the crash table out loud |
| 3:10 | **Capstone** and questions to take back | |

### Two days: engineers, in the notebooks

| Day | Morning | Afternoon |
|---|---|---|
| 1 | Labs 0-3 (understand, tools, connect) | Lab 4 with a Claude key, then Lab 5 |
| 2 | Labs 6-8 (memory, teams) | Lab 9 and the capstone; each table presents its design |

### One week, one lab a day (about 90 minutes each)

Labs 0+1, 2, 3, 4, 5+6, 7, 8, 9, capstone. Ask people to bring one task from their own work to Lab 0 and carry it
through every lab.

## What to say at each lab

| Lab | Open with | The moment |
|---|---|---|
| 0 | "Last track answered Asha. Today it fixes her problem." | The trace: turn 3 asked for the wrong payment |
| 1 | "What's the cheapest agent call?" "The one you don't make." | Calibration: same accuracy, honest confidence |
| 2 | "The model never touches the bank. It asks." | The SMS retry with and without a key |
| 3 | "Text from outside is data, not orders." | The forum post's instruction, wrapped and unwrapped |
| 4 | "An agent is a loop, and every turn re-sends everything." | 25 turns, 32¢, still failed |
| 5 | "What does the model see?" | The careless summary that forgot 13 disputes |
| 6 | "Which three things about Asha matter right now?" | Her old Pune address, filtered out |
| 7 | "What should never be remembered?" | The card number and the Luhn check |
| 8 | "Every team pattern needs a guardrail." | Split by date: coverage fails |
| 9 | "The harness is the product." | Rerun without keys: two disputes, two texts |
| Capstone | "Budget the task, not the call." | Cache off: over 6¢ |

## Where people get stuck

- **"Is the offline agent fake?"** It's a fixed policy in place of the model, so runs are repeatable. Everything
  around it (validation, retries, limits, checkpoints, the goal check) is the real harness. With a key, Claude
  drives the same harness.
- **"Why did Claude's run differ from the offline one?"** Models choose differently each time; that's the point of
  Lab 9's eval. The goal check, not the trace, says whether it worked.
- **Idempotency keys** confuse non-engineers. Use the analogy of a cheque number: the bank won't cash the same
  number twice.
- **Little's law** comes back three times (Labs 0, 7, capstone). Say so; it's the one formula worth remembering.
- **Standard error** (Lab 9): stress the practical rule: 200 eval tasks can't see a 1-point change; about 800 can.

## A note on the deck

The Advanced deck's chain slide cites "System Design 12, Retries". In the System Design track, SD 12 is *Throughput
vs latency*; retries are covered by SD 20 (timeouts), SD 21 (circuit breakers) and SD 22 (model fallbacks). The labs
link those.
