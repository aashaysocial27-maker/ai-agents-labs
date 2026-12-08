"""Lab 1 · Understand: intent classification (Agents 7) and skipping the LLM when you can (29)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "01_understand"

CELLS = [
    md(f"""
# Lab 1 · Understand

{colab_badge(NAME)}

**Time:** about 50 minutes · **Level:** beginner · **Runs:** free, no key needed

Before HelpDesk does anything, it must work out **what Asha wants**, and whether the request needs a model at all.
"What's my balance?" is an API call and a template. "PowerCo took my bill twice" needs an agent. Sending everything to
the agent is the most expensive way to be slow.
"""),
    concept_header(1),
    md("## Setup"),
    code(SETUP),
    code('''# Load the course helpers: checks, message understanding and the bank's pretend world.
#   Why: an agent must first understand what the customer wants.
from agentlab import checks, understand, world'''),
    md(f"""
## Part A · What does she want? {concept_tag(7)}

A small, fast classifier (here: keyword evidence and a softmax; in production a fine-tuned small model, about 20 ms)
gives an **intent**, a **confidence**, and the **slots** the next step needs (biller, amount, date).
"""),
    code('''# Try four messages: Asha's, a balance question, a lost card, and a vague one.
#   Why: real messages range from clear to unclear.
for m in [world.ASHA, "What's my balance?", "Block my card, I lost it", "hmm the thing from before"]:
    # Print what the classifier thinks each one wants, and how sure it is.
    #   Why: the agent's next step depends on getting this right.
    print(understand.classify(m))'''),
    md("""
Three bands decide what happens next: **act** at 0.85 or more, **confirm** with one short question between 0.60 and
0.85, **ask** an open question below 0.60. On a million messages a day (illustrative):
"""),
    code('''# Show the confidence bands and what to do in each.
#   Why: act when sure, ask when unsure, hand to a person when lost.
display(pd.DataFrame(understand.BANDS))'''),
    md(f"""
## Part B · Is 0.9 really 0.9? {concept_tag(7)}

Thresholds only work if the confidence is **honest**: of the messages scored 0.9, about 90% should be right. Raw
classifiers are usually over-confident. **Temperature scaling** divides the scores by one number fitted on test data;
the answers don't change, only how sure they claim to be.
"""),
    code('''# Show whether the stated confidence matches how often it's right (calibration).
#   Why: "90% sure" must really mean right 9 times in 10, or the bands mislead.
display(pd.DataFrame(understand.calibration()))
# Print the temperature that best corrects the confidence.
#   Why: a simple fix that makes the bands trustworthy.
print("Fitted temperature:", understand.fit_temperature())'''),
    md("""
On 48 test messages, accuracy is the same (90%) but the **expected calibration error** falls from about 0.10 to
under 0.01, and wrong *actions* (acting on a wrong intent at ≥ 0.85) fall from 4 to 1.

## Part C · Skip the LLM when you can """ + concept_tag(29) + """

Each intent has a path: **code** (an API and a template), **one model call**, the **agent**, or a **clarifying
question**. The route table comes from offline evals: the cheapest path that's good enough for that intent.
"""),
    code('''# Show which route each kind of message takes: plain code, one model call, the agent, or a question back.
#   Why: most messages don't need an expensive agent.
display(pd.DataFrame(understand.route_table()))'''),
    md("""
**✏️ Exercise 1 · What does a route mix cost?** Write `mix_cost(shares, cents, per_day)`: for each path, share of
messages × cents per message; add them up; × messages a day; ÷ 100 for dollars; round to 2 places.
"""),
    code('''# Define the daily cost of a mix of routes.
#   Why: routing saves money only if the mix is right.
def mix_cost(shares, cents, per_day):
    # Add up each route's share times its cost in cents, times messages a day, in dollars.
    #   Why: the daily bill.
    return round(sum(shares[k] * cents[k] for k in shares) * per_day / 100, 2)

# Check your function.
#   Why: the costs below depend on it.
mix_cost = checks.check_mix_cost(mix_cost)
# Work out the daily cost with routing.
#   Why: a realistic mix of routes.
routed = mix_cost({"code": 0.35, "one call": 0.25, "agent": 0.30, "ask": 0.10},
                  {"code": 0.0, "one call": 0.5, "agent": 3.0, "ask": 0.1}, 1_000_000)
# Print it next to sending everything to the agent.
#   Why: shows what routing saves.
print(f"Routed: ${routed:,.0f} a day · everything to the agent: ${mix_cost({'agent': 1}, {'agent': 3.0}, 1_000_000):,.0f}")''',
         '''# Define the daily cost of a mix of routes.
#   Why: routing saves money only if the mix is right.
def mix_cost(shares, cents, per_day):
    # Your turn: work out the daily cost.
    #   Why: routing saves money only if the mix is right.
    raise NotImplementedError   # ✏️ Σ share × cents, × per_day, ÷ 100, round(…, 2)

# Check your function.
#   Why: the costs below depend on it.
mix_cost = checks.check_mix_cost(mix_cost)
# Work out the daily cost with routing.
#   Why: a realistic mix of routes.
routed = mix_cost({"code": 0.35, "one call": 0.25, "agent": 0.30, "ask": 0.10},
                  {"code": 0.0, "one call": 0.5, "agent": 3.0, "ask": 0.1}, 1_000_000)
# Print it next to sending everything to the agent.
#   Why: shows what routing saves.
print(f"Routed: ${routed:,.0f} a day · everything to the agent: ${mix_cost({'agent': 1}, {'agent': 3.0}, 1_000_000):,.0f}")'''),
    code('''# Compare routing setups on accuracy and cost.
#   Why: choose the setup from evidence.
display(pd.DataFrame(understand.compare_routing()))'''),
    md("""
Routing cuts the agent's share of the bill by about two-thirds ($30,000 → $10,350 a day) and the mean wait from 9 s
to about 3 s, because a balance check answered by code takes 0.1 s.
"""),
    *playground("🎯 1 · Understand", "Type messages, switch calibration off, and read the route table."),
    md("""
## Questions to take back
1. What share of our requests could plain code answer reliably today?
2. When our classifier says 0.9, have we checked that it's right 90% of the time?
3. What does a wrong *action* cost us, compared with asking the customer one question?
"""),
    *quick_check(1),
]
