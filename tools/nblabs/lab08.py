"""Lab 8 · Team up: research / writer split (Agents 25), orchestrator-worker (26), handoffs (27), A2A (34)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "08_team_up"

CELLS = [
    md(f"""
# Lab 8 · Team up

{colab_badge(NAME)}

**Time:** about 55 minutes · **Level:** intermediate to advanced · **Runs:** free, no key needed

Some work is better split: one agent researches and another writes; an orchestrator hands 40 payments to four
workers; the front desk hands Asha to the Disputes specialist; and PowerCo's **own** agent, in another company,
confirms the duplicate. This lab builds each, with the guardrail that keeps it safe.
"""),
    concept_header(8),
    md("## Setup"),
    code(SETUP),
    code('''from agentlab import checks, team
# What: Load the course helpers: checks and multi-agent team tools. Why: some jobs are better split across several agents.'''),
    md(f"""
## Part A · Research, then write {concept_tag(25)}

The researcher has tools and a big context full of raw results, including a forum post claiming "3 days". It hands
over a short **fact sheet**: every fact with a source. The writer sees only the sheet and a style guide.
"""),
    code('''sheet = team.fact_sheet(include_web_rumour=True)
# What: Build a fact sheet from several researcher agents, including a web rumour. Why: a writer should only use checked facts.
display(pd.DataFrame(sheet["facts"]))
# What: Show the facts and where each came from. Why: the rumour should be marked unverified.
print(team.write(sheet))   # What: Print what the writer agent produces from them. Why: check it leaves out the rumour.
display(pd.DataFrame(team.context_sizes()))
# What: Show how big each agent's context is. Why: splitting keeps each one small and focused.
print(team.split_value())
# What: Print whether splitting was worth it here. Why: more agents cost more, so the split must pay off.'''),
    md("""
The writer cites only trusted refs and ignores the forum post; its context is about 180 tokens, small enough for a
cheap model. In the deck's numbers, unsupported claims fall from 4.5% to 1% for about 0.3¢ a task.

## Part B · An orchestrator and workers """ + concept_tag(26) + """

A Business customer's 40 supplier payments, about 2 s each to check. Four workers take 10 each (by **id**), return
typed findings, and the orchestrator checks **coverage** before merging.
"""),
    code('''display(pd.DataFrame(team.workers_table()))
# What: Show time and cost for different numbers of worker agents. Why: find where adding more stops helping.
print(team.orchestrate(4, by="id"))   # What: Split the work across 4 workers by id. Why: an even split.
print(team.orchestrate(4, by="date"))
# What: Split it across 4 workers by date. Why: a skewed split, where one worker gets most of it.'''),
    md("""
**✏️ Exercise 1 · Coverage.** Write `coverage_ok(chunks, ids)`: true only if every id appears exactly once across the
workers' chunks.
"""),
    code('''def coverage_ok(chunks, ids):
    # What: Define a check that the split covers every item exactly once. Why: a missed item is a customer whose dispute nobody handles.
    return sorted(i for c in chunks for i in c) == sorted(ids)
    # What: Compare all the items handed out with the full list, both sorted. Why: catches both gaps and duplicates.

coverage_ok = checks.check_coverage_ok(coverage_ok)
# What: Check your function. Why: makes sure it catches both problems.''',
         '''def coverage_ok(chunks, ids):
    # What: Define a check that the split covers every item exactly once. Why: a missed item is a customer whose dispute nobody handles.
    raise NotImplementedError   # ✏️ every id exactly once: compare sorted lists
    # What: Your turn: check every id appears exactly once. Why: a missed item is a customer whose dispute nobody handles.

coverage_ok = checks.check_coverage_ok(coverage_ok)
# What: Check your function. Why: makes sure it catches both problems.'''),
    code('''print(team.worth_it(4), team.worth_it(40), sep="\\n")
# What: Print whether a team is worth it for 4 items and for 40. Why: small jobs are cheaper for one agent.'''),
    md(f"""
3.2× faster for 40 items; for 4 items, planning and merging cost more than they save. Rule: workers only for ten or
more independent items.

## Part C · Handing the conversation on {concept_tag(27)}

After a handoff the specialist **owns** the conversation. It gets a short structured note, not the whole history.
"""),
    code('''print(team.handoff_demo())   # What: Print a handoff from one agent to another. Why: see what's passed along.
print(team.note_vs_history())
# What: Print a handoff note compared with passing the whole history. Why: a short note is cheaper and clearer.
display(pd.DataFrame(team.HANDOFF_VS_ORCHESTRATION))
# What: Show when to hand off and when to orchestrate. Why: pick the right pattern.'''),
    md("Card fraud worded as a dispute bounces between Disputes and Cards. With and without guardrails:"),
    code('''print("no guardrails:", " → ".join(team.route("card fraud worded as a dispute", None, False)))
# What: Route a tricky case with no limits. Why: agents can pass a case back and forth forever.
print("max 3 handoffs:", " → ".join(team.route("card fraud worded as a dispute", 3, False)))
# What: Route it with at most 3 handoffs. Why: a hard cap stops the loop.
print("+ no handing back without new information:", " → ".join(team.route("card fraud worded as a dispute")))
# What: Route it with no handing back unless there's new information. Why: stops pointless back-and-forth.'''),
    md(f"""
## Part D · Another company's agent {concept_tag(34)}

PowerCo publishes an **Agent Card**; the Disputes agent sends a message and follows the **task** through its states.
`input-required` is normal: answer it. Past a 10 s timeout, carry on and mark the check pending.
"""),
    code('''print(team.world.AGENT_CARD)
# What: Print the partner agent's card: what it does and how to reach it. Why: agents from different companies need to know what each other can do.
for kw in ({}, {"reference": None}, {"slow": True}):
    # What: Try three cases: normal, missing reference, and slow. Why: test how it handles problems.
    a = team.a2a_check(**kw)   # What: Run the check with that agent (A2A). Why: see the outcome.
    print(kw, "→", a["outcome"], f"({a['total seconds']} s)")
    # What: Print the case, the outcome and the time taken. Why: one line per case.
    display(pd.DataFrame(a["steps"]))   # What: Show each step. Why: see where it went wrong, if it did.
display(pd.DataFrame(team.A2A_VS_MCP))
# What: Show A2A compared with MCP. Why: A2A connects agents to agents; MCP connects agents to tools.'''),
    *playground("🤝 8 · Team up", "Let the forum post in, split by date, take the guardrails off, slow PowerCo down."),
    md("""
## Questions to take back
1. Where would separating "find the facts" from "write the reply" stop unsupported claims reaching customers?
2. When one agent hands a customer to another, does the customer have to repeat themselves?
3. Which partners could confirm things agent-to-agent instead of by email? What happens when they're slow?
"""),
    *quick_check(8),
]
