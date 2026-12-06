"""Lab 9 · Production: harness engineering (Agents 35), LangGraph (13), OpenAI Agents SDK (33), state and checkpoints
(14), human in the loop (15), checkpoint pruning (43)."""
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
    code('''from agentlab import checks, production as P'''),
    md(f"""
## Part A · The harness is the product {concept_tag(35)}

Same task, same model: switch one harness part off at a time and check the result **in code**.
"""),
    code('''display(pd.DataFrame(P.harness_ablation()))'''),
    md("""
Without validation it disputes the wrong payment; without reflection the reply promises "3 days"; without limits a
broken tool costs 32¢ and still fails. Only the full harness finishes the task correctly.

How do you know a change helps? An eval of 200 tasks, run after each change (the deck's ladder, illustrative):
"""),
    code('''display(pd.DataFrame(P.ladder_table()))
display(pd.DataFrame(P.rerun_noise()))'''),
    md("""
The **same** harness, run five times, moves by several points: models aren't deterministic. So a 1-point gain on 200
tasks is noise.

**✏️ Exercise 1 · How sure is the score?** Write `standard_error(p, n)`: √(p(1 − p) / n), in percentage points
(× 100), rounded to 2 places.
"""),
    code('''import math
def standard_error(p, n):
    return round(math.sqrt(p * (1 - p) / n) * 100, 2)

standard_error = checks.check_standard_error(standard_error)
print("n=200:", standard_error(0.85, 200), "points · n=800:", standard_error(0.85, 800), "points")
print("tasks for ±1.3 points:", P.tasks_needed(0.85, 0.0126))''',
         '''import math
def standard_error(p, n):
    raise NotImplementedError   # ✏️ √(p(1 − p) / n) × 100, round(…, 2)

standard_error = checks.check_standard_error(standard_error)
print("n=200:", standard_error(0.85, 200), "points · n=800:", standard_error(0.85, 800), "points")
print("tasks for ±1.3 points:", P.tasks_needed(0.85, 0.0126))'''),
    md("Compare versions on the **same** tasks: count what newly passes and what newly fails, per category."),
    code('''print(P.paired(3, 4))'''),
    md(f"""
## Part B · A graph with checkpoints {concept_tag(13, 14)}

Asha's task as a graph: understand → plan → act (looping over the plan) → notify → reflect → reply. After every node
the state is saved. Then the worker **dies right after sending the SMS**, before saving.
"""),
    code('''g = P.run_graph()
print(g["status"], "·", " → ".join(g["visits"]), "·", len(g["store"].rows), "checkpoints")
display(pd.DataFrame(P.crash_and_resume()))
print(P.checkpoint_cost())'''),
    md("""
Resuming re-runs one node; rerunning with keys is correct but repeats 9 nodes; rerunning **without** keys opens a
second dispute and sends a second text. Exactly-once doesn't survive a crash: **at-least-once plus idempotent side
effects** does.

## Part C · Waiting for a person """ + concept_tag(15) + """

A ₹7,800 duplicate is above the ₹5,000 limit. The graph pauses before `create_dispute`, saves its state, and waits.
Priya, a disputes officer, decides hours later, on any worker: the run resumes from the checkpoint.
"""),
    code('''for amount, decision in ((1_200, True), (7_800, True), (7_800, False)):
    print(P.approval_demo(amount, decision))
print(P.reviewers())
display(pd.DataFrame(P.threshold()))'''),
    md(f"""
Where to set the threshold: review when the expected loss of not reviewing (amount × the agent's error rate) is more
than a review costs (about ₹30 of staff time).

## Part D · Frameworks {concept_tag(13, 33)}

What you'd otherwise build yourself. The code below isn't run here; it's the same design in each framework.
"""),
    code('''display(pd.DataFrame(P.FRAMEWORKS))
print(P.LANGGRAPH_CODE)
print()
print(P.AGENTS_SDK_CODE)
print(P.spans())'''),
    md(f"""
## Part E · Checkpoints pile up {concept_tag(43)}

120,000 durable runs a day × 6 checkpoints × 40 KB:
"""),
    code('''display(pd.DataFrame(P.storage()))
print(P.prune(g["store"]))
print(P.nightly_delete())'''),
    *playground("🏭 9 · Production", "Change the amount and Priya's decision; read the ablation."),
    md("""
## Questions to take back
1. How many eval tasks back our last "it's better" claim, and was it compared on the same tasks?
2. If a server dies mid-task, which side effects could happen twice?
3. Which agent actions need a person first, and how many a day would that be?
"""),
    *quick_check(9),
]
