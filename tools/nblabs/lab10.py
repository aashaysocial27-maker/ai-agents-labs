"""Lab 10 · Capstone: the Disputes agent end to end, budgeted, priced and written up."""
from nbcommon import SETUP, code, colab_badge, md, playground, quick_check

NAME = "10_capstone"

CELLS = [
    md(f"""
# Capstone · Design the Disputes agent

{colab_badge(NAME)}

**Time:** about 60 minutes · **Level:** all · **Runs:** free, no key needed

Everything in one place: Asha's task stage by stage against a **budget** (≤ 12 s at the 95th percentile, ≤ 6¢), a
**capacity and cost plan** for 300,000 agent tasks a day, and the **decision register**: one decision per concept.
Change the levers, see what they're worth, and save your design.
"""),
    md("## Setup"),
    code(SETUP),
    code('''from agentlab import capstone, checks
# What: Load the course helpers: the capstone and checks. Why: the capstone puts every earlier lab together into one design.'''),
    md("""
## Part A · Asha's task, stage by stage

Times add up along the critical path; the memory job runs after the reply, off her path.
"""),
    code('''d = capstone.Design()
# What: Start from the course's design with every lever on. Why: the design to test against the budget.
display(pd.DataFrame(capstone.budget(d)))
# What: Show the time and cost of each stage. Why: see where the seconds and cents go.
print(capstone.within_budget(d))
# What: Print whether it's within budget. Why: the promise is 12 seconds and 6 cents per task.'''),
    md("""
**✏️ Exercise 1 · Within budget?** Write `task_ok(stage_seconds, stage_cents)`: true if the seconds add up to 12 or
less and the cents to 6 or less.
"""),
    code('''def task_ok(stage_seconds, stage_cents, max_s=12.0, max_cents=6.0):
    # What: Define whether a task is within the time and cost budget. Why: the service promise every design is judged by.
    return sum(stage_seconds) <= max_s and sum(stage_cents) <= max_cents
    # What: Total seconds and total cents must both be within their limits. Why: fast but expensive, or cheap but slow, both fail.

task_ok = checks.check_task_ok(task_ok)   # What: Check your function. Why: makes sure it applies both limits.''',
         '''def task_ok(stage_seconds, stage_cents, max_s=12.0, max_cents=6.0):
    # What: Define whether a task is within the time and cost budget. Why: the service promise every design is judged by.
    raise NotImplementedError   # ✏️ both totals within the budget
    # What: Your turn: check both totals against the budget. Why: the service promise every design is judged by.

task_ok = checks.check_task_ok(task_ok)   # What: Check your function. Why: makes sure it applies both limits.'''),
    md("""
## Part B · 300,000 tasks a day

The agent loop is most of the bill, which is why its levers (cache, routing, fewer turns) matter most.
"""),
    code('''display(pd.DataFrame(capstone.plan(d)))
# What: Show the plan of stages for the design. Why: the order the agent works in.'''),
    md("""
## Part C · What each lever is worth

Switch one off at a time:
"""),
    code('''rows = []   # What: Start an empty list of results. Why: one row per lever.
for lever in ["prompt_cache", "parallel_lookups", "reflection", "writer_split", "route_with_code", "checkpoints"]:
    # What: Switch off each lever in turn. Why: see what each one is worth.
    c = capstone.compare(capstone.Design(**{lever: False}))
    # What: Measure the design without it. Why: time and cost change.
    rows.append({"switched off": lever, "task seconds": c["task seconds (yours)"], "task ¢": c["task ¢ (yours)"],
                 "$ a day": c["$ a day (yours)"], "in budget": c["in budget (≤ 12 s, ≤ 6¢)"]})
    # What: Record the time, cost per task, cost per day, and whether it's still in budget. Why: a lever that keeps you in budget earns its place.
display(pd.DataFrame(rows))   # What: Show the table. Why: the case for each choice.'''),
    md("""
Without the prompt cache the task goes over 6¢; without routing the daily bill nearly triples; without reflection
and the writer it's cheaper, but Lab 9 showed the reply then promises the wrong refund time. Checkpoints cost about
$50 a day here; their value is the second dispute and second text they prevent after a crash.

## Part D · The decision register
"""),
    code('''display(pd.DataFrame(capstone.decisions()))
# What: Show the key design decisions and the reasons for them. Why: a reviewer can follow and challenge each one.'''),
    md("""
## Part E · Your design

**✏️ Exercise 2.** Pick your levers and volume, write one sentence for a manager, and save it. Your file
`agent_design.json` is what you'd bring to the design review.
"""),
    code('''mine = capstone.Design(messages_per_day=1_500_000)
# What: Your design, at 1.5 million messages a day. Why: plan for next year's volume, not today's.
print(capstone.compare(mine))   # What: Print it compared with the course's design. Why: see the effect of your changes.
path = capstone.save(mine, notes="Keep all levers; plan for 1.5 M messages a day by next year.")
# What: Save it with your recommendation. Why: the next track builds on it.
print("Saved", path)   # What: Print where it was saved. Why: so you can find it.''',
         '''mine = capstone.Design(messages_per_day=1_500_000)      # ✏️ change levers, e.g. reflection=False
# What: Your design: change levers here, at 1.5 million messages a day. Why: plan for next year's volume, not today's.
print(capstone.compare(mine))   # What: Print it compared with the course's design. Why: see the effect of your changes.
path = capstone.save(mine, notes="")                        # ✏️ your recommendation, one sentence
# What: Save it with your one-sentence recommendation. Why: the next track builds on it.
print("Saved", path)   # What: Print where it was saved. Why: so you can find it.'''),
    *playground("🏁 Capstone · Your design", "Pick levers and volume, and read the one-page summary."),
    md("""
## Where next

You've now followed one customer task through four tracks: the **LLM** that writes, the **RAG** pipeline that finds
the right policy, the **system** that serves a million chats a day, and the **agent** that acts. The decision
register above is the agent's architecture on one page.

## Questions to take back
1. What is our task budget (seconds and cents), and what enforces it?
2. Which three levers matter most for our bill, and are they on?
3. Which decision in the register would we make differently, and why?
"""),
    *quick_check(10),
]
