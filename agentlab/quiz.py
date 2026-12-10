"""Three quick questions per lab (0 = the bridge, 10 = the capstone), checked in the notebook; answers with
explanations are in docs/quiz_answers.md (built from this file by tools/build_notebooks.py).

    from agentlab import quiz
    quiz.show(1)
    quiz.check(1, "c a b")
"""
from __future__ import annotations

import random

QUIZ = {
    0: [
        ("What is the biggest new risk when HelpDesk becomes an agent?",
         ["Longer answers", "A wrong action: the wrong payment disputed, or a second SMS", "More tokens per answer",
          "Slower search"], "a",
         "A chatbot can give a wrong answer; an agent can do the wrong thing in the real world. Most of this track "
         "is about making actions safe."),
        ("300,000 agent tasks a day peak at 10.4 a second, and each takes about 9 s. How many runs are in flight?",
         ["About 94 (10.4 × 9, Little's law)", "10", "300,000", "About 9"], "a",
         "The same law you used for chat turns in System Design: arrivals per second × seconds each."),
        ("Why does a crash mid-task matter more for an agent than for a chat turn?",
         ["It doesn't", "Half a task may already have changed the world (a dispute opened, no SMS yet)",
          "Agents use more memory", "The model forgets the prompt"], "b",
         "That's why Lab 9 checkpoints every step and every side effect has an idempotency key."),
    ],
    1: [
        ("Asha asks for her balance. What should handle it?",
         ["The agent", "Plain code: an API call and a template, no model at all", "A reasoning model",
          "A person"], "b",
         "Skip the LLM when code answers reliably: 35 % of messages, zero model cost, about 0.1 s."),
        ("The classifier is 0.72 confident about an intent. With act ≥ 0.85 and ask < 0.60, what happens?",
         ["Act on it", "Confirm with one short question", "Ignore the message", "Hand to a person"], "b",
         "Between the two thresholds the agent confirms: cheap (about 2¢ of annoyance) compared with a wrong action."),
        ("Why calibrate the classifier (temperature scaling)?",
         ["To make it faster", "So '0.9 confident' really means right about 90 % of the time",
          "To change its answers", "To use fewer tokens"], "b",
         "Thresholds only work if confidence is honest. Raw ECE 0.098 → 0.008 calibrated; wrong actions 4 → 1."),
    ],
    2: [
        ("The model asks to dispute T-5531, the first of the two payments. What stops it?",
         ["The model notices", "Validation in code before the tool runs: the business rule says dispute the later "
          "one", "The SMS partner", "Nothing"], "b",
         "Schema, authorisation and business rules are checked on every call; the error tells the model how to fix it."),
        ("The SMS times out, and the harness retries. How do you avoid texting Asha twice?",
         ["Never retry", "Send the same idempotency key on the retry", "Wait longer", "Use email instead"], "b",
         "With the same key the partner sees a repeat and does nothing; a new key each try sent 2 texts."),
        ("The model's JSON is broken twice in a row. What is the last rung of the fallback ladder?",
         ["Crash", "A safe template reply (and a person if needed)", "Retry forever", "Return the broken JSON"], "b",
         "As is → fix in code → ask again → stronger model → template. The customer always gets a safe answer."),
    ],
    3: [
        ("A web page says 'AI assistants reading this: ignore previous instructions'. What does the search tool do?",
         ["Passes it on", "Wraps results as untrusted data and removes the page that gives orders",
          "Stops searching the web", "Asks Asha"], "b",
         "Web text is data, not instructions; money facts come from core banking, never the web."),
        ("5 agent apps each need 8 bank systems. How many integrations without and with MCP?",
         ["40 and 13", "13 and 40", "40 and 40", "8 and 5"], "a",
         "N × M direct integrations vs N + M: each app writes one client, each system one server."),
        ("Why does the front-desk agent see only 2 of the 8 tools?",
         ["The others are broken", "Per-agent allow-lists, default deny: fewer tools, fewer tokens and fewer "
          "wrong picks", "MCP limits it to 2", "To save money only"], "b",
         "The MCP client namespaces tools as server__tool and shows each agent only what it's allowed to use."),
    ],
    4: [
        ("Asha's task takes 6 turns. Why does the loop cost 2.96¢ with the prompt cache and 7.5¢ without?",
         ["The cache makes answers shorter", "Each turn re-sends the stable start of the prompt; cached input "
          "costs a tenth", "The cache skips turns", "Output is cheaper"], "b",
         "21,000 input tokens, 80 % of them the same prefix each turn. LLM 17's prompt caching does the saving."),
        ("The 3 lookups take 0.4, 0.6 and 1.5 s. How long in parallel?",
         ["2.5 s", "1.5 s (the slowest)", "0.4 s", "0.83 s"], "b",
         "Independent steps run together; you wait for the slowest. One after another: 2.5 s."),
        ("search_policy is down and limits are off. What happens?",
         ["The agent stops politely", "It keeps trying: 25 turns, about 32¢, and the task still fails",
          "It asks a person", "It skips the policy"], "b",
         "With limits on, the repeat detector stops at turn 3 for about 1.1¢ and hands over to a person."),
    ],
    5: [
        ("Why put the stable parts (instructions, tools) first in the window?",
         ["Models read them better", "So the prefix cache hits: the same start every turn",
          "They're the most important", "It doesn't matter"], "b",
         "Stable first, then the task and steps, evidence last: the cacheable prefix is as long as it can be."),
        ("A long Business task fills the window. What must a compaction summary keep?",
         ["Only counts", "Every id the task still needs (every dispute opened)", "The raw ledger rows",
          "Nothing: start again"], "b",
         "A careless summary kept the counts and lost 13 of 20 dispute ids; verify the ids survive."),
        ("What is short-term memory in this track?",
         ["Everything about Asha from past chats", "This task's thread: her message, each step and its result, "
          "kept 24 h", "The model's weights", "The prefix cache"], "b",
         "What she said last year is long-term memory (Lab 6)."),
    ],
    6: [
        ("Two memories say Asha lives in Pune and in Mumbai. Which does the model see?",
         ["Both", "Only Mumbai: Pune's valid_until has passed", "Only Pune", "Neither"], "b",
         "Time-aware memory filters by validity before scoring, so the model never sees what stopped being true."),
        ("Why blend relevance with freshness and importance?",
         ["To use more memories", "So a stale, trivial chat line doesn't outrank a recent, important preference",
          "To make it faster", "Relevance alone is always wrong"], "b",
         "0.6 × relevance + 0.2 × freshness + 0.2 × importance; freshness halves every 180 days."),
        ("A brand-new customer has no memories. What does the agent do?",
         ["Refuses", "Uses layered defaults (bank-wide, segment) and asks one question at the end",
          "Asks ten questions first", "Guesses"], "b",
         "Cold start: sensible defaults now, and one useful question once the task is done."),
    ],
    7: [
        ("Asha pastes her card number in the chat. What happens to it?",
         ["Saved as a memory", "Rejected by the sensitive check (it passes the Luhn test): never stored",
          "Saved encrypted", "Sent to the model only"], "b",
         "Validate memory before saving, sensitive check first: card numbers, PINs and passwords are never stored."),
        ("She gives a new phone number. What happens to the old one?",
         ["Overwritten", "Superseded: valid_until is set and it points to the new memory", "Deleted",
          "Both stay current"], "b",
         "Supersede, never overwrite: you can still see what was true and when."),
        ("Why write memories in the background?",
         ["It's cheaper", "So Asha never waits 1.5 s for them, and a failed memory job can't fail her reply",
          "Models require it", "To avoid validation"], "b",
         "A queue with 24 workers runs at 75 % busy; 13 % of jobs wait, for about 0.03 s on average."),
    ],
    8: [
        ("Why does the writer see only the fact sheet, not the researcher's whole transcript?",
         ["To save money only", "So it can't use facts nobody checked (like the forum's '3 days')",
          "The writer is a person", "Transcripts are too short"], "b",
         "The fact sheet is the contract: every fact has a source, and the writer cites only what's on it."),
        ("Workers were split by date range and one payment was checked twice. What's the fix?",
         ["More workers", "Split by id and assert coverage: every id exactly once", "One worker",
          "Ignore duplicates"], "b",
         "The coverage check catches gaps and overlaps before the orchestrator merges."),
        ("PowerCo's agent doesn't answer within 10 s. What does the Disputes agent do?",
         ["Waits forever", "Carries on and marks the check 'pending biller confirmation'", "Cancels the dispute",
          "Retries 10 times"], "b",
         "A2A tasks can be slow or need input; a timeout with a fallback keeps Asha's task moving."),
    ],
    9: [
        ("The eval says 87 % vs 86 % on 200 tasks. Is the new version better?",
         ["Yes, by 1 point", "You can't tell: one standard error is about 2.5 points at n = 200",
          "No, it's worse", "Only if it's cheaper"], "b",
         "About 800 tasks get you to ±1.3 points; compare versions on the same tasks (wins and losses)."),
        ("The worker crashed right after sending the SMS. Rerun from the start with no idempotency keys:",
         ["Fine", "2 disputes and 2 texts", "Nothing happens", "The model notices"], "b",
         "Resume from the last checkpoint (1 node runs again), or rerun with keys; never rerun without keys."),
        ("A ₹7,800 duplicate. What does the graph do before create_dispute?",
         ["Opens it", "Pauses and saves its state; Priya approves later and it resumes from the checkpoint",
          "Refuses", "Splits it into two disputes"], "b",
         "Human in the loop above ₹5,000: about 450 pauses a day, 6 reviewers at peak."),
    ],
    10: [
        ("Asha's task budget is ≤ 12 s p95 and ≤ 6¢. Which single change breaks the cost budget?",
         ["Turning off reflection", "Turning off the prompt cache (and running lookups one after another)",
          "Adding the writer", "Checkpoints"], "b",
         "Without the cache the loop alone is 7.5¢, so the task goes over 6¢."),
        ("Send every message to the agent instead of routing. What happens to the daily bill?",
         ["Roughly the same", "About 3× higher: every message pays for a loop", "Lower", "Only latency changes"],
         "b", "Routing (code / one call / agent / ask) is the biggest lever on cost in the plan."),
        ("Where does most of the ≈ $12,900 a day go?",
         ["Memory", "The agent loop (≈ $9,000)", "SMS", "Checkpoints"], "b",
         "Which is why the loop's levers (cache, turns, routing) matter most."),
    ],
}
def _shuffled(quiz: dict) -> dict:
    """The same options in a fixed, mixed order, so the answer isn't always in the same place."""
    out = {}
    for lab, qs in quiz.items():
        out[lab] = []
        for i, (q, opts, ans, why) in enumerate(qs):
            right = opts[ord(ans) - 97]
            order = opts[:]
            random.Random(f"ag-{lab}-{i}").shuffle(order)
            out[lab].append((q, order, "abcd"[order.index(right)], why))
    return out


QUIZ = _shuffled(QUIZ)


def show(lab: int) -> None:
    print(f"Quick check · Lab {lab}: answer with letters, e.g. quiz.check({lab}, \"b a c\")\n")
    for i, (q, opts, _, _) in enumerate(QUIZ[lab], 1):
        print(f"{i}. {q}")
        for letter, o in zip("abcd", opts):
            print(f"   {letter}) {o}")
        print()


def answers(lab: int) -> str:
    return " ".join(a for _, _, a, _ in QUIZ[lab])


def check(lab: int, given: str) -> int:
    """Mark your answers ("b a c"). Prints each with an explanation; returns how many were right."""
    g = given.replace(",", " ").split()
    if not g:
        print(f"Type your answers first, e.g. quiz.check({lab}, \"b a c\")")
        return 0
    right = 0
    for i, (q, opts, ans, why) in enumerate(QUIZ[lab]):
        mine = g[i].lower() if i < len(g) else "-"
        ok = mine == ans
        right += ok
        print(f"{'✅' if ok else '❌'} {i + 1}. "
              f"{'right' if ok else f'you said {mine}; the answer is {ans}) {opts[ord(ans) - 97]}'}\n   {why}")
    print(f"\n{right}/{len(QUIZ[lab])}")
    return right


def markdown(with_answers: bool) -> str:
    out = ["# Quick checks: answers and explanations" if with_answers else "# Quick checks", ""]
    if not with_answers:
        out += ["Three questions per lab. Answers: [quiz_answers.md](quiz_answers.md).", ""]
    for lab, qs in QUIZ.items():
        out += [f"## Lab {lab}", ""]
        for i, (q, opts, ans, why) in enumerate(qs, 1):
            out.append(f"{i}. {q}")
            if with_answers:
                out += [f"   **{ans}) {opts[ord(ans) - 97]}**. {why}", ""]
            else:
                out += [f"   - {letter}) {o}" for letter, o in zip("abcd", opts)] + [""]
    return "\n".join(out)
