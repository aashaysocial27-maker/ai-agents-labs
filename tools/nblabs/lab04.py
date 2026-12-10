"""Lab 4 · Loop & plan: the agent loop (Agents 14), ReAct (15), planning (16), parallel steps (17), reflection (18),
stop conditions (19)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "04_loop_and_plan"

CELLS = [
    md(f"""
# Lab 4 · Loop & plan

{colab_badge(NAME)}

**Time:** about 75 minutes · **Level:** intermediate · **Runs:** free offline; with a Claude key, Claude itself
chooses the tools (about 3-6¢ a run, inside the session's spending cap)

An agent is a loop: **think → act → observe**, until the task is done or something says stop. This lab runs Asha's
task through the loop, prices it, speeds it up, checks the reply before she sees it, and makes sure a broken tool
can't keep the loop going forever.
"""),
    concept_header(4),
    md("## Setup"),
    code(SETUP),
    code('''from agentlab import agent, checks, world
# What: Load the course helpers: the agent, checks and the bank's pretend world. Why: they let you watch the agent loop safely.

MODEL = "offline"      # ✏️ with a Claude key, try "haiku" or "sonnet": Claude picks the tools, the harness checks them
# What: Choose who drives the agent: the offline demo, or a Claude model with a key. Why: the harness checks every tool call either way.'''),
    md(f"""
## Part A · The loop {concept_tag(14, 15)}

Each turn the model writes a one-sentence **thought**, asks for one or more tools (**act**), and reads the results
(**observe**): the ReAct pattern. The harness runs the tools, validates them (Lab 2) and keeps count.
"""),
    code('''r = agent.run(MODEL)
# What: Run the agent on Asha's case. Why: follow the loop: think, call tools, read results, repeat.
print(r.driver)   # What: Print who drove it. Why: real model or demo.
display(pd.DataFrame(agent.trace(r)))   # What: Show each turn and tool call. Why: every action must be traceable.
display(pd.DataFrame([agent.summary(r)]))
# What: Show the totals: turns, tokens, cost and time. Why: what one task costs the bank.
print("Reply:", r.reply)   # What: Print the reply. Why: what Asha would see.'''),
    md("""
Offline: 6 turns, 7 tool calls, about 9 s and 3.4¢. The thoughts are logged with every call, so a person can read why
the agent did what it did.

## Part B · Why the loop costs what it costs

Every turn **re-sends the whole prompt so far**: instructions, tool definitions, Asha's context (2,800 tokens, the
same every turn) plus each step's results (about 280 tokens more per turn). Six turns re-send 21,000 input tokens.
The stable start is read from the **prompt cache** at a tenth of the price.
"""),
    code('''display(pd.DataFrame(agent.loop_tokens()))
# What: Show the tokens sent on each turn of the loop. Why: every turn resends everything so far, so cost grows fast.'''),
    md("""
**✏️ Exercise 1 · Price the loop.** Write `loop_cost(input_tokens, cached_share, output_tokens)` in **cents**: fresh
input at $3 per million tokens, cached input at $0.30, output at $15; round to 3 places.
"""),
    code('''def loop_cost(input_tokens, cached_share, output_tokens):
    # What: Define the cost of one turn in cents, with part of the input cached. Why: caching the repeated start of each turn is the biggest saving in a loop.
    fresh = input_tokens * (1 - cached_share)   # What: The input that isn't cached. Why: it's charged at full price.
    return round((fresh * 3.0 + input_tokens * cached_share * 0.3 + output_tokens * 15.0) / 1e6 * 100, 3)
    # What: Fresh input at full price, cached input at a tenth, plus output, in cents. Why: one turn's cost.

loop_cost = checks.check_loop_cost(loop_cost)   # What: Check your function. Why: the comparison below depends on it.
print(f"cached: {loop_cost(21_000, 0.8, 800)}¢ · no cache: {loop_cost(21_000, 0.0, 800)}¢")
# What: Print the cost with and without caching. Why: shows how much caching saves.''',
         '''def loop_cost(input_tokens, cached_share, output_tokens):
    # What: Define the cost of one turn in cents, with part of the input cached. Why: caching the repeated start of each turn is the biggest saving in a loop.
    raise NotImplementedError   # ✏️ (fresh × 3 + cached × 0.3 + output × 15) / 1e6 × 100
    # What: Your turn: work out the cost of one turn. Why: caching the repeated start of each turn is the biggest saving in a loop.

loop_cost = checks.check_loop_cost(loop_cost)   # What: Check your function. Why: the comparison below depends on it.
print(f"cached: {loop_cost(21_000, 0.8, 800)}¢ · no cache: {loop_cost(21_000, 0.0, 800)}¢")
# What: Print the cost with and without caching. Why: shows how much caching saves.'''),
    code('''display(pd.DataFrame(agent.growth()))
# What: Show how tokens and cost grow with each turn. Why: long loops get expensive quickly, which is why limits matter.'''),
    md("""
Total input grows with the **square** of the turns: 20 turns cost about seven times what 6 do. Fewer turns is the
biggest saving, and that's what planning and parallel steps buy.

## Part C · Plan, then run independent steps together """ + concept_tag(16, 17) + """

A plan is a small graph: which step needs which. Steps that don't depend on each other run at the same time; the
task takes as long as its **critical path**.
"""),
    code('''display(pd.DataFrame(agent.PLAN))
# What: Show the agent's plan: the steps and what each depends on. Why: steps that don't depend on each other can run at once.
print(agent.critical_path())
# What: Print the longest chain of dependent steps. Why: it sets the minimum time the task can take.
print(agent.parallel_time())   # What: Print the time if independent steps run in parallel. Why: customers wait less.'''),
    code('''for parallel in (True, False):
    # What: Run with lookups in parallel, then one after another. Why: measure the difference.
    r2 = agent.run(parallel=parallel)   # What: Run the agent. Why: same task, different scheduling.
    print(f"parallel lookups={parallel}: {r2.seconds} s")
    # What: Print how long it took. Why: parallel lookups cut the wait.'''),
    md(f"""
## Part D · Check before she sees it {concept_tag(18)}

The draft reply says *"refunds take 3 days"*: a figure from a news site, not the policy. Reflection compares the
draft with the **fact sheet** (what the tools actually returned) and a short rubric, and fixes it.
"""),
    code('''obs = [c for t in agent.run().turns for c in t["calls"]]          # what the tools returned
# What: Collect what the tools returned in a run. Why: the facts the reply must match.
check = agent.reflection(agent.draft_reply(obs), obs)
# What: Write a draft reply and check it against those facts (reflection). Why: catch mistakes before the customer sees them.
print("draft:", check["draft"]); print("issues:", check["issues"]); print("final:", check["final"])
# What: Print the draft, the problems found and the final reply. Why: see what the check fixed.
print(check["rubric"])   # What: Print the checklist used. Why: what a good reply must contain.'''),
    md(f"""
## Part E · Knowing when to stop {concept_tag(19)}

Policy search is down. With limits off, the loop keeps trying; with limits on (turns, tool calls, seconds, dollars,
and a **repeat detector**: the same failing call 3 times), it stops and hands over to a person.
"""),
    code('''for label, lim in (("no limits", agent.Limits.none()), ("limits on", agent.Limits())):
    # What: Run without and with limits, with the policy search tool broken. Why: a broken tool can trap an agent in an endless, costly loop.
    rb = agent.run(limits=lim, w=world.World(broken=("search_policy",)))
    # What: Run the agent. Why: see how each copes.
    print(f"{label:9} stopped: {rb.stopped:55} turns {len(rb.turns):2}  cost {rb.usd * 100:.2f}¢  done: {agent.goal_check(rb)['task done']}")
    # What: Print why it stopped, the turns, the cost and whether the task was done. Why: limits stop runaway costs and hand over cleanly.'''),
    md("""
Without limits: 25 turns and about 32¢ for a task that fails anyway. With them: stopped at turn 3 for about 1.1¢,
and a colleague picks it up. Set limits at about 1.3× your 99th percentile, and check **done** in code, never on the
model's word.
"""),
    *playground("🔁 4 · Loop & plan", "Switch harness parts off one at a time; with a key, let Claude drive."),
    md("""
## Questions to take back
1. How many model turns does our typical task take, and what's the cost of each extra turn?
2. Which steps in our tasks could run at the same time?
3. What stops our agent if a tool is down? Who gets the task then?
"""),
    *quick_check(4),
]
