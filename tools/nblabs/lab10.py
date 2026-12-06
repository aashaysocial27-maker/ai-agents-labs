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
    code('''from agentlab import capstone, checks'''),
    md("""
## Part A · Asha's task, stage by stage

Times add up along the critical path; the memory job runs after the reply, off her path.
"""),
    code('''d = capstone.Design()
display(pd.DataFrame(capstone.budget(d)))
print(capstone.within_budget(d))'''),
    md("""
**✏️ Exercise 1 · Within budget?** Write `task_ok(stage_seconds, stage_cents)`: true if the seconds add up to 12 or
less and the cents to 6 or less.
"""),
    code('''def task_ok(stage_seconds, stage_cents, max_s=12.0, max_cents=6.0):
    return sum(stage_seconds) <= max_s and sum(stage_cents) <= max_cents

task_ok = checks.check_task_ok(task_ok)''',
         '''def task_ok(stage_seconds, stage_cents, max_s=12.0, max_cents=6.0):
    raise NotImplementedError   # ✏️ both totals within the budget

task_ok = checks.check_task_ok(task_ok)'''),
    md("""
## Part B · 300,000 tasks a day

The agent loop is most of the bill, which is why its levers (cache, routing, fewer turns) matter most.
"""),
    code('''display(pd.DataFrame(capstone.plan(d)))'''),
    md("""
## Part C · What each lever is worth

Switch one off at a time:
"""),
    code('''rows = []
for lever in ["prompt_cache", "parallel_lookups", "reflection", "writer_split", "route_with_code", "checkpoints"]:
    c = capstone.compare(capstone.Design(**{lever: False}))
    rows.append({"switched off": lever, "task seconds": c["task seconds (yours)"], "task ¢": c["task ¢ (yours)"],
                 "$ a day": c["$ a day (yours)"], "in budget": c["in budget (≤ 12 s, ≤ 6¢)"]})
display(pd.DataFrame(rows))'''),
    md("""
Without the prompt cache the task goes over 6¢; without routing the daily bill nearly triples; without reflection
and the writer it's cheaper, but Lab 9 showed the reply then promises the wrong refund time. Checkpoints cost about
$50 a day here; their value is the second dispute and second text they prevent after a crash.

## Part D · The decision register
"""),
    code('''display(pd.DataFrame(capstone.decisions()))'''),
    md("""
## Part E · Your design

**✏️ Exercise 2.** Pick your levers and volume, write one sentence for a manager, and save it. Your file
`agent_design.json` is what you'd bring to the design review.
"""),
    code('''mine = capstone.Design(messages_per_day=1_500_000)
print(capstone.compare(mine))
path = capstone.save(mine, notes="Keep all levers; plan for 1.5 M messages a day by next year.")
print("Saved", path)''',
         '''mine = capstone.Design(messages_per_day=1_500_000)      # ✏️ change levers, e.g. reflection=False
print(capstone.compare(mine))
path = capstone.save(mine, notes="")                        # ✏️ your recommendation, one sentence
print("Saved", path)'''),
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
