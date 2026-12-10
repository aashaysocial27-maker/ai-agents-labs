"""Lab 9 · Production: harness engineering (Agents 38), LangGraph (39), OpenAI Agents SDK (40), state and checkpoints
(14), human in the loop (42), checkpoint pruning (43)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "09_production"

CELLS = [
    md(f"""
# Lab 9 · Production

{colab_badge(NAME)}

**Time:** about 75 minutes · **Level:** advanced · **Runs:** free, no key needed

The model is one part. What makes an agent reliable is the **harness** around it: the evals that prove a change
helps, the state that survives a crash, the pause that waits for a person, and the housekeeping that stops checkpoints
filling the disk.
"""),
    concept_header(9),
    md("## Setup"),
    code(SETUP),
    code('''from agentlab import checks, production as P
# What: Load the course helpers: checks and production tools. Why: this lab is about running agents reliably for real customers.'''),
    md(f"""
## Part A · The harness is the product {concept_tag(38)}

Same task, same model: switch one harness part off at a time and check the result **in code**.
"""),
    code('''display(pd.DataFrame(P.harness_ablation()))
# What: Show how much each part of the harness adds, by switching each one off in turn. Why: keep the parts that earn their cost.'''),
    md("""
Without validation it disputes the wrong payment; without reflection the reply promises "3 days"; without limits a
broken tool costs 32¢ and still fails. Only the full harness finishes the task correctly.

How do you know a change helps? An eval of 200 tasks, run after each change (the deck's ladder, illustrative):
"""),
    code('''display(pd.DataFrame(P.ladder_table()))
# What: Show the ladder of tests, from quick checks to full runs. Why: cheap tests catch most problems before expensive ones run.
display(pd.DataFrame(P.rerun_noise()))
# What: Show how much scores change when the same test is re-run. Why: agents vary, so one run can mislead.'''),
    md("""
The **same** harness, run five times, moves by several points: models aren't deterministic. So a 1-point gain on 200
tasks is noise.

**✏️ Exercise 1 · How sure is the score?** Write `standard_error(p, n)`: √(p(1 − p) / n), in percentage points
(× 100), rounded to 2 places.
"""),
    code('''import math   # What: Load the maths tools. Why: for the square root.
def standard_error(p, n):
    # What: Define the standard error of a success rate. Why: tells you how much a score could be off by chance.
    return round(math.sqrt(p * (1 - p) / n) * 100, 2)
    # What: The square root of p times (1 - p) divided by n, in percentage points. Why: more tasks give a smaller error.

standard_error = checks.check_standard_error(standard_error)
# What: Check your function. Why: the numbers below depend on it.
print("n=200:", standard_error(0.85, 200), "points · n=800:", standard_error(0.85, 800), "points")
# What: Print the error for 200 and 800 tasks. Why: four times the tasks halves the error.
print("tasks for ±1.3 points:", P.tasks_needed(0.85, 0.0126))
# What: Print how many tasks are needed for about 1.3 points. Why: plan the size of the test set.''',
         '''import math   # What: Load the maths tools. Why: for the square root.
def standard_error(p, n):
    # What: Define the standard error of a success rate. Why: tells you how much a score could be off by chance.
    raise NotImplementedError   # ✏️ √(p(1 − p) / n) × 100, round(…, 2)
    # What: Your turn: work out the standard error. Why: tells you how much a score could be off by chance.

standard_error = checks.check_standard_error(standard_error)
# What: Check your function. Why: the numbers below depend on it.
print("n=200:", standard_error(0.85, 200), "points · n=800:", standard_error(0.85, 800), "points")
# What: Print the error for 200 and 800 tasks. Why: four times the tasks halves the error.
print("tasks for ±1.3 points:", P.tasks_needed(0.85, 0.0126))
# What: Print how many tasks are needed for about 1.3 points. Why: plan the size of the test set.'''),
    md("Compare versions on the **same** tasks: count what newly passes and what newly fails, per category."),
    code('''print(P.paired(3, 4))
# What: Print a paired comparison of two versions on the same tasks. Why: comparing on the same tasks needs far fewer runs to spot a real difference.'''),
    md(f"""
## Part B · A graph with checkpoints {concept_tag(39, 41)}

Asha's task as a graph: understand → plan → act (looping over the plan) → notify → reflect → reply. After every node
the state is saved. Then the worker **dies right after sending the SMS**, before saving.
"""),
    code('''g = P.run_graph()
# What: Run the agent as a graph that saves a checkpoint after each step. Why: a crash mustn't lose a customer's half-finished task.
print(g["status"], "·", " → ".join(g["visits"]), "·", len(g["store"].rows), "checkpoints")
# What: Print the status, the steps visited and the checkpoints saved. Why: see the saved progress.
display(pd.DataFrame(P.crash_and_resume()))
# What: Show a crash and a resume from the last checkpoint. Why: the task continues without repeating steps.
print(P.checkpoint_cost())   # What: Print what checkpoints cost. Why: storage and time, weighed against safety.'''),
    md("""
Resuming re-runs one node; rerunning with keys is correct but repeats 9 nodes; rerunning **without** keys opens a
second dispute and sends a second text. Exactly-once doesn't survive a crash: **at-least-once plus idempotent side
effects** does.

## Part C · Waiting for a person """ + concept_tag(42) + """

A ₹7,800 duplicate is above the ₹5,000 limit. The graph pauses before `create_dispute`, saves its state, and waits.
Priya, a disputes officer, decides hours later, on any worker: the run resumes from the checkpoint.
"""),
    code('''for amount, decision in ((1_200, True), (7_800, True), (7_800, False)):
    # What: Try three cases: a small refund approved, a large one approved, and a large one refused. Why: big actions need a person to approve them.
    print(P.approval_demo(amount, decision))
    # What: Print what happens in each. Why: the agent must wait for, and respect, the decision.
print(P.reviewers())   # What: Print how many reviewers are needed. Why: approvals need staff, which is a cost.
display(pd.DataFrame(P.threshold()))
# What: Show the effect of different approval thresholds. Why: a lower threshold is safer but needs more reviewers.'''),
    md(f"""
Where to set the threshold: review when the expected loss of not reviewing (amount × the agent's error rate) is more
than a review costs (about ₹30 of staff time).

## Part D · Frameworks {concept_tag(39, 40)}

What you'd otherwise build yourself. The code below isn't run here; it's the same design in each framework.
"""),
    code('''display(pd.DataFrame(P.FRAMEWORKS))
# What: Show the main agent frameworks compared. Why: choose one that fits your needs.
print(P.LANGGRAPH_CODE)   # What: Print example code in LangGraph. Why: see the same agent in a real framework.
print()   # What: Print a blank line. Why: keeps the two examples apart.
print(P.AGENTS_SDK_CODE)   # What: Print example code in an agents SDK. Why: compare the styles.
print(P.spans())   # What: Print the traced steps (spans) of a run. Why: tracing shows where time and money went.'''),
    md(f"""
## Part E · Checkpoints pile up {concept_tag(43)}

120,000 durable runs a day × 6 checkpoints × 40 KB:
"""),
    code('''display(pd.DataFrame(P.storage()))
# What: Show how much storage runs and checkpoints take. Why: storage grows every day and must be planned.
print(P.prune(g["store"]))   # What: Print what pruning old checkpoints removes. Why: keep only what's needed.
print(P.nightly_delete())
# What: Print what the nightly deletion removes. Why: data must not be kept longer than allowed.'''),
    *playground("🏭 9 · Production", "Change the amount and Priya's decision; read the ablation."),
    md("""
## Questions to take back
1. How many eval tasks back our last "it's better" claim, and was it compared on the same tasks?
2. If a server dies mid-task, which side effects could happen twice?
3. Which agent actions need a person first, and how many a day would that be?
"""),
    *quick_check(9),
]
