"""Lab 5 · Context: context engineering (Agents 20), short-term memory (21), context compaction (22)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "05_context"

CELLS = [
    md(f"""
# Lab 5 · Context

{colab_badge(NAME)}

**Time:** about 50 minutes · **Level:** intermediate · **Runs:** free, no key needed

The model sees only what's in its window, every turn. Too little and it guesses; too much and it's slow, expensive and
distracted. This lab builds the window for Asha's 4th turn against an 8,000-token budget, keeps the task's own
thread tidy, and compacts a long task without losing what it must remember.
"""),
    concept_header(5),
    md("## Setup"),
    code(SETUP),
    code('''from agentlab import checks, context
# What: Load the course helpers: checks and context tools. Why: what the agent sees on each turn decides both quality and cost.'''),
    md(f"""
## Part A · What goes in, in what order {concept_tag(20)}

Every part that *could* go in, with a priority (0 = must keep) and whether it is the same every turn (**stable**).
"""),
    code('''display(pd.DataFrame(context.parts_for_asha()))
# What: Show every part that could go into the agent's prompt for Asha, with its size and priority. Why: not everything fits, so something has to be left out.'''),
    md("""
**✏️ Exercise 1 · Fit the budget.** Write `fit(parts, budget)`. Each part is `(name, tokens, priority)`. Sort by
priority (lowest first), drop from the end until the total fits, and return the names in priority order.
"""),
    code('''def fit(parts, budget):
    # What: Define fitting the parts into a token budget. Why: the most important information must always make it in.
    kept = sorted(parts, key=lambda p: p[2])
    # What: Sort the parts by priority, most important first. Why: the least important are dropped first.
    while sum(p[1] for p in kept) > budget:   # What: While the total is over budget: Why: keep going until it fits.
        kept.pop()   # What: Drop the least important remaining part. Why: lose the cheapest information first.
    return [p[0] for p in kept]   # What: Return the names of the parts kept. Why: what the agent will see.

fit = checks.check_fit(fit)   # What: Check your function. Why: the result below depends on it.
parts = [(p["part"], p["tokens"], p["priority"]) for p in context.parts_for_asha()]
# What: Get Asha's parts as name, tokens and priority. Why: the input to your function.
print(fit(parts, context.BUDGET))   # What: Print what fits the budget. Why: check the essentials survived.''',
         '''def fit(parts, budget):
    # What: Define fitting the parts into a token budget. Why: the most important information must always make it in.
    raise NotImplementedError   # ✏️ sort by priority, drop from the end until it fits
    # What: Your turn: sort by priority and drop from the end until it fits. Why: the most important information must always make it in.

fit = checks.check_fit(fit)   # What: Check your function. Why: the result below depends on it.
parts = [(p["part"], p["tokens"], p["priority"]) for p in context.parts_for_asha()]
# What: Get Asha's parts as name, tokens and priority. Why: the input to your function.
print(fit(parts, context.BUDGET))   # What: Print what fits the budget. Why: check the essentials survived.'''),
    md("""
Then **order** it: stable parts first, so the prompt cache reuses the same start every turn; the evidence the model
must use last, where models attend best in a long prompt.
"""),
    code('''b = context.build()   # What: Build the full prompt for Asha's case. Why: see the final layout.
display(pd.DataFrame(b["rows"]))   # What: Show each part. Why: what's in it and in what order.
print({k: v for k, v in b.items() if k != "rows"})   # What: Print the totals. Why: size and cost of the prompt.
display(pd.DataFrame(context.compare_orders()))
# What: Compare different orders of the parts. Why: stable parts first lets caching cut the cost.'''),
    md("""
"Everything we have" (every memory, the whole policy library) doesn't even fit the 8,000-token window, and would cost
about eight times as much per turn. Of the two budgeted windows, only the stable-first order gets a cacheable
prefix.

## Part B · The task's own thread """ + concept_tag(21) + """

Short-term memory is this task's working state, kept for 24 hours. Old, bulky tool results are replaced by a
one-line note once they're 3 turns old; the ids stay.
"""),
    code('''print(context.SHORT_TERM)   # What: Print the short-term memory rules. Why: what the agent keeps between turns.
display(pd.DataFrame({"turn": range(1, 7),
                      "kept in full": [r["thread tokens"] for r in context.thread(clear_after=None)],
                      "cleared after 3 turns": [r["thread tokens"] for r in context.thread(clear_after=3)]}))
# What: Show the conversation size per turn, kept in full versus cleared after 3 turns. Why: clearing old tool results stops the prompt growing without limit.'''),
    md(f"""
## Part C · A long task: compaction {concept_tag(22)}

Sharma Traders (a Business customer) asks HelpDesk to check 60 supplier payments and dispute the duplicates. Each
step's notes are bulky. When the window passes 70% of the budget, older steps are replaced by a **summary** and the
last 5 are kept in full. Then the harness **checks every dispute id is still known**.
"""),
    code('''for label, kw in (("no compaction", {"at": 1.0}), ("careless summary (counts only)", {"keep_ids": False}),
                  ("summary keeps every id", {})):
    # What: Try three approaches for long tasks: no compaction, a careless summary, and a summary that keeps every id. Why: a summary that drops ids makes the agent lose track of disputes it opened.
    rows = context.compaction(**kw)   # What: Run the long task that way. Why: see what's remembered at the end.
    last = rows[-1]   # What: Take the last step. Why: the final state.
    print(f"{label:32} steps done {last['step']:2}  window {last['window tokens']:5}  "
          f"ids known {last['dispute ids still known']:6}  {last['event']}")
    # What: Print steps done, window size, ids still known and what happened. Why: a good summary saves tokens without losing the facts.'''),
    md("""
Without compaction the window overflows at step 45 and the task fails. A careless summary finishes but forgets 13 of
the 20 disputes it opened, so the final report is wrong. A summary that keeps the ids, checked in code, finishes
with all 20.
"""),
    *playground("🪟 5 · Context", "Change the order, put everything in, and try a careless summary."),
    md("""
## Questions to take back
1. What goes into our model's window each turn, and does anyone own that list?
2. Which parts are the same every turn (cacheable), and are they first?
3. For long tasks, what must never be lost when the history is summarised, and do we check it?
"""),
    *quick_check(5),
]
