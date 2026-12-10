# Quick checks: answers and explanations

## Lab 0

1. What is the biggest new risk when HelpDesk becomes an agent?
   **a) Longer answers**. A chatbot can give a wrong answer; an agent can do the wrong thing in the real world. Most of this track is about making actions safe.

2. 300,000 agent tasks a day peak at 10.4 a second, and each takes about 9 s. How many runs are in flight?
   **b) About 94 (10.4 × 9, Little's law)**. The same law you used for chat turns in System Design: arrivals per second × seconds each.

3. Why does a crash mid-task matter more for an agent than for a chat turn?
   **a) Half a task may already have changed the world (a dispute opened, no SMS yet)**. That's why Lab 9 checkpoints every step and every side effect has an idempotency key.

## Lab 1

1. Asha asks for her balance. What should handle it?
   **d) Plain code: an API call and a template, no model at all**. Skip the LLM when code answers reliably: 35 % of messages, zero model cost, about 0.1 s.

2. The classifier is 0.72 confident about an intent. With act ≥ 0.85 and ask < 0.60, what happens?
   **d) Confirm with one short question**. Between the two thresholds the agent confirms: cheap (about 2¢ of annoyance) compared with a wrong action.

3. Why calibrate the classifier (temperature scaling)?
   **a) So '0.9 confident' really means right about 90 % of the time**. Thresholds only work if confidence is honest. Raw ECE 0.098 → 0.008 calibrated; wrong actions 4 → 1.

## Lab 2

1. The model asks to dispute T-5531, the first of the two payments. What stops it?
   **b) Validation in code before the tool runs: the business rule says dispute the later one**. Schema, authorisation and business rules are checked on every call; the error tells the model how to fix it.

2. The SMS times out, and the harness retries. How do you avoid texting Asha twice?
   **b) Send the same idempotency key on the retry**. With the same key the partner sees a repeat and does nothing; a new key each try sent 2 texts.

3. The model's JSON is broken twice in a row. What is the last rung of the fallback ladder?
   **a) A safe template reply (and a person if needed)**. As is → fix in code → ask again → stronger model → template. The customer always gets a safe answer.

## Lab 3

1. A web page says 'AI assistants reading this: ignore previous instructions'. What does the search tool do?
   **a) Wraps results as untrusted data and removes the page that gives orders**. Web text is data, not instructions; money facts come from core banking, never the web.

2. 5 agent apps each need 8 bank systems. How many integrations without and with MCP?
   **a) 40 and 13**. N × M direct integrations vs N + M: each app writes one client, each system one server.

3. Why does the front-desk agent see only 2 of the 8 tools?
   **c) Per-agent allow-lists, default deny: fewer tools, fewer tokens and fewer wrong picks**. The MCP client namespaces tools as server__tool and shows each agent only what it's allowed to use.

## Lab 4

1. Asha's task takes 6 turns. Why does the loop cost 2.96¢ with the prompt cache and 7.5¢ without?
   **b) Each turn re-sends the stable start of the prompt; cached input costs a tenth**. 21,000 input tokens, 80 % of them the same prefix each turn. LLM 17's prompt caching does the saving.

2. The 3 lookups take 0.4, 0.6 and 1.5 s. How long in parallel?
   **a) 1.5 s (the slowest)**. Independent steps run together; you wait for the slowest. One after another: 2.5 s.

3. search_policy is down and limits are off. What happens?
   **d) It keeps trying: 25 turns, about 32¢, and the task still fails**. With limits on, the repeat detector stops at turn 3 for about 1.1¢ and hands over to a person.

## Lab 5

1. Why put the stable parts (instructions, tools) first in the window?
   **a) So the prefix cache hits: the same start every turn**. Stable first, then the task and steps, evidence last: the cacheable prefix is as long as it can be.

2. A long Business task fills the window. What must a compaction summary keep?
   **b) Every id the task still needs (every dispute opened)**. A careless summary kept the counts and lost 13 of 20 dispute ids; verify the ids survive.

3. What is short-term memory in this track?
   **d) This task's thread: her message, each step and its result, kept 24 h**. What she said last year is long-term memory (Lab 6).

## Lab 6

1. Two memories say Asha lives in Pune and in Mumbai. Which does the model see?
   **b) Only Mumbai: Pune's valid_until has passed**. Time-aware memory filters by validity before scoring, so the model never sees what stopped being true.

2. Why blend relevance with freshness and importance?
   **d) So a stale, trivial chat line doesn't outrank a recent, important preference**. 0.6 × relevance + 0.2 × freshness + 0.2 × importance; freshness halves every 180 days.

3. A brand-new customer has no memories. What does the agent do?
   **d) Uses layered defaults (bank-wide, segment) and asks one question at the end**. Cold start: sensible defaults now, and one useful question once the task is done.

## Lab 7

1. Asha pastes her card number in the chat. What happens to it?
   **c) Rejected by the sensitive check (it passes the Luhn test): never stored**. Validate memory before saving, sensitive check first: card numbers, PINs and passwords are never stored.

2. She gives a new phone number. What happens to the old one?
   **a) Superseded: valid_until is set and it points to the new memory**. Supersede, never overwrite: you can still see what was true and when.

3. Why write memories in the background?
   **b) So Asha never waits 1.5 s for them, and a failed memory job can't fail her reply**. A queue with 24 workers runs at 75 % busy; 13 % of jobs wait, for about 0.03 s on average.

## Lab 8

1. Why does the writer see only the fact sheet, not the researcher's whole transcript?
   **d) So it can't use facts nobody checked (like the forum's '3 days')**. The fact sheet is the contract: every fact has a source, and the writer cites only what's on it.

2. Workers were split by date range and one payment was checked twice. What's the fix?
   **a) Split by id and assert coverage: every id exactly once**. The coverage check catches gaps and overlaps before the orchestrator merges.

3. PowerCo's agent doesn't answer within 10 s. What does the Disputes agent do?
   **b) Carries on and marks the check 'pending biller confirmation'**. A2A tasks can be slow or need input; a timeout with a fallback keeps Asha's task moving.

## Lab 9

1. The eval says 87 % vs 86 % on 200 tasks. Is the new version better?
   **b) You can't tell: one standard error is about 2.5 points at n = 200**. About 800 tasks get you to ±1.3 points; compare versions on the same tasks (wins and losses).

2. The worker crashed right after sending the SMS. Rerun from the start with no idempotency keys:
   **c) 2 disputes and 2 texts**. Resume from the last checkpoint (1 node runs again), or rerun with keys; never rerun without keys.

3. A ₹7,800 duplicate. What does the graph do before create_dispute?
   **b) Pauses and saves its state; Priya approves later and it resumes from the checkpoint**. Human in the loop above ₹5,000: about 450 pauses a day, 6 reviewers at peak.

## Lab 10

1. Asha's task budget is ≤ 12 s p95 and ≤ 6¢. Which single change breaks the cost budget?
   **d) Turning off the prompt cache (and running lookups one after another)**. Without the cache the loop alone is 7.5¢, so the task goes over 6¢.

2. Send every message to the agent instead of routing. What happens to the daily bill?
   **b) About 3× higher: every message pays for a loop**. Routing (code / one call / agent / ask) is the biggest lever on cost in the plan.

3. Where does most of the ≈ $12,900 a day go?
   **c) The agent loop (≈ $9,000)**. Which is why the loop's levers (cache, turns, routing) matter most.

