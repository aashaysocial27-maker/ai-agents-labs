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
    code('''from agentlab import checks, team'''),
    md(f"""
## Part A · Research, then write {concept_tag(25)}

The researcher has tools and a big context full of raw results, including a forum post claiming "3 days". It hands
over a short **fact sheet**: every fact with a source. The writer sees only the sheet and a style guide.
"""),
    code('''sheet = team.fact_sheet(include_web_rumour=True)
display(pd.DataFrame(sheet["facts"]))
print(team.write(sheet))
display(pd.DataFrame(team.context_sizes()))
print(team.split_value())'''),
    md("""
The writer cites only trusted refs and ignores the forum post; its context is about 180 tokens, small enough for a
cheap model. In the deck's numbers, unsupported claims fall from 4.5% to 1% for about 0.3¢ a task.

## Part B · An orchestrator and workers """ + concept_tag(26) + """

A Business customer's 40 supplier payments, about 2 s each to check. Four workers take 10 each (by **id**), return
typed findings, and the orchestrator checks **coverage** before merging.
"""),
    code('''display(pd.DataFrame(team.workers_table()))
print(team.orchestrate(4, by="id"))
print(team.orchestrate(4, by="date"))'''),
    md("""
**✏️ Exercise 1 · Coverage.** Write `coverage_ok(chunks, ids)`: true only if every id appears exactly once across the
workers' chunks.
"""),
    code('''def coverage_ok(chunks, ids):
    return sorted(i for c in chunks for i in c) == sorted(ids)

coverage_ok = checks.check_coverage_ok(coverage_ok)''',
         '''def coverage_ok(chunks, ids):
    raise NotImplementedError   # ✏️ every id exactly once: compare sorted lists

coverage_ok = checks.check_coverage_ok(coverage_ok)'''),
    code('''print(team.worth_it(4), team.worth_it(40), sep="\\n")'''),
    md(f"""
3.2× faster for 40 items; for 4 items, planning and merging cost more than they save. Rule: workers only for ten or
more independent items.

## Part C · Handing the conversation on {concept_tag(27)}

After a handoff the specialist **owns** the conversation. It gets a short structured note, not the whole history.
"""),
    code('''print(team.handoff_demo())
print(team.note_vs_history())
display(pd.DataFrame(team.HANDOFF_VS_ORCHESTRATION))'''),
    md("Card fraud worded as a dispute bounces between Disputes and Cards. With and without guardrails:"),
    code('''print("no guardrails:", " → ".join(team.route("card fraud worded as a dispute", None, False)))
print("max 3 handoffs:", " → ".join(team.route("card fraud worded as a dispute", 3, False)))
print("+ no handing back without new information:", " → ".join(team.route("card fraud worded as a dispute")))'''),
    md(f"""
## Part D · Another company's agent {concept_tag(34)}

PowerCo publishes an **Agent Card**; the Disputes agent sends a message and follows the **task** through its states.
`input-required` is normal: answer it. Past a 10 s timeout, carry on and mark the check pending.
"""),
    code('''print(team.world.AGENT_CARD)
for kw in ({}, {"reference": None}, {"slow": True}):
    a = team.a2a_check(**kw)
    print(kw, "→", a["outcome"], f"({a['total seconds']} s)")
    display(pd.DataFrame(a["steps"]))
display(pd.DataFrame(team.A2A_VS_MCP))'''),
    *playground("🤝 8 · Team up", "Let the forum post in, split by date, take the guardrails off, slow PowerCo down."),
    md("""
## Questions to take back
1. Where would separating "find the facts" from "write the reply" stop unsupported claims reaching customers?
2. When one agent hands a customer to another, does the customer have to repeat themselves?
3. Which partners could confirm things agent-to-agent instead of by email? What happens when they're slow?
"""),
    *quick_check(8),
]
