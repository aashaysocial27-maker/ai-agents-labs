"""Lab 0 · From System Design to agents: HelpDesk stops answering and starts doing."""
from nbcommon import SD_REPO, SETUP, code, colab_badge, md, playground, quick_check
from agentlab import concepts

NAME = "00_from_system_design_to_agents"

CELLS = [
    md(f"""
# Lab 0 · From System Design to agents

{colab_badge(NAME)}

**Time:** about 40 minutes · **Level:** beginner · **Runs:** free, no key needed

In the [System Design track]({SD_REPO}) HelpDesk learned to answer a million chat turns a day: fast, cheap, and
still standing when a provider fails. But it only **answered**. On **3 December at 10:20** Asha types:

> *"PowerCo took my electricity bill twice. Please sort it out, and text me when it's done."*

An answer ("here's how to raise a dispute") leaves the work to her. An **agent** does it: finds the two ₹1,200
payments, checks with PowerCo, opens dispute **DR-4471** for the second one, texts her, and replies citing the
policy. This track builds that agent in nine steps.

> ### 🗺️ The nine steps of this track
> **1** Understand · **2** Use tools · **3** Connect · **4** Loop & plan · **5** Context · **6** Recall ·
> **7** Remember · **8** Team up · **9** Production · then the **capstone**: your agent, budgeted and priced.

Every concept is numbered as in the AI Agents decks ("Agents n"). When a concept builds on one you met in an earlier
track, a box links to it in one line ("LLM n", "RAG n", "SD n"): a pointer, not a re-lesson.
"""),
    md("## Setup"),
    code(SETUP),
    code('''from IPython.display import HTML, Markdown, display
# What: Load tools to show web content, formatted text and tables in the notebook. Why: results are easier to judge when laid out clearly.
from agentlab import agent, bridge, checks, concepts, world
# What: Load the course helpers: the agent, the bridge, checks, concepts and the bank's pretend world. Why: they let you watch an agent act safely, with no real accounts touched.
display(HTML(concepts.map_html()))
# What: Show the map linking each agents concept to the earlier tracks. Why: build on what learners already know.'''),
    md("""
## Part A · Answer it, or do it

The same message through last track's HelpDesk (one grounded model call) and through this track's agent. The agent
here runs on a **rules-based policy** in place of the model, so it's free and the same every time; Lab 4 shows how to
let Claude choose the tools instead.
"""),
    code('''display(pd.DataFrame(bridge.chatbot_vs_agent()).set_index("").T)
# What: Compare a chatbot with an agent, side by side. Why: an agent doesn't just answer; it takes actions, which raises the stakes.'''),
    md("""
The agent makes 6 model calls and 7 tool calls, takes about 9 s and costs about 3.4¢, against one call, 2.6 s and
under 1¢. What Asha gets is different in kind: **money moves**. So does what can go wrong: a chatbot can give a
wrong answer; an agent can take a **wrong action**: dispute the wrong payment, text her twice, promise a refund
date the policy doesn't make. Most of this track is about making actions safe.

Here is the agent's run, step by step: what it thought, which tool it called, and what came back.
"""),
    code('''r = agent.run()   # What: Run the agent on Asha's case. Why: see it plan, call tools and finish the job.
display(pd.DataFrame(agent.trace(r)))   # What: Show each step it took. Why: every action must be traceable.
print("Reply:", r.reply)   # What: Print its reply to Asha. Why: what the customer would see.'''),
    md("""
Notice turn 3: the agent asked to dispute **T-5531**, the *first* payment, and the harness refused before anything
ran (Lab 2). Turn 5: the SMS gateway timed out and the retry used the same idempotency key, so Asha got one text, not
two (Lab 2). The final reply was checked and corrected before she saw it (Lab 4).

"Done" is checked **in code**, against the world, not taken from the model's word:
"""),
    code('''display(pd.DataFrame([agent.goal_check(r)]).T.rename(columns={0: "ok"}))
# What: Check whether the agent met the goal, step by step. Why: a friendly reply isn't enough; the right actions must have happened.'''),
    md(f"""
## Part B · How many runs at once?

Of a million customer messages a day, about 30% need the agent (Lab 1 routes the rest more cheaply): 300,000 tasks.
At the 3× peak that's 10.4 a second, and each takes about 9 s.

**✏️ Exercise 1 · Runs in flight.** You used **Little's law** for chat turns in the System Design track. Use it again:
*runs in flight = tasks arriving per second × seconds each*.
"""),
    code('''def in_flight(per_second, seconds):
    # What: Define how many agent runs are in progress at once. Why: it decides how much capacity the service needs at the peak.
    return per_second * seconds
    # What: Tasks per second times seconds per task. Why: agents take longer than chats, so many more run at once.

in_flight = checks.check_in_flight(in_flight)   # What: Check your function. Why: the number below depends on it.
print(f"Agent runs in flight at peak: {in_flight(10.4, 9):.0f}")
# What: Print the runs in progress at the peak. Why: the load the design must handle.''',
         '''def in_flight(per_second, seconds):
    # What: Define how many agent runs are in progress at once. Why: it decides how much capacity the service needs at the peak.
    raise NotImplementedError   # ✏️ tasks per second × seconds each
    # What: Your turn: work out the runs in progress. Why: it decides how much capacity the service needs at the peak.

in_flight = checks.check_in_flight(in_flight)   # What: Check your function. Why: the number below depends on it.
print(f"Agent runs in flight at peak: {in_flight(10.4, 9):.0f}")
# What: Print the runs in progress at the peak. Why: the load the design must handle.'''),
    code('''display(pd.DataFrame([bridge.peak_agent_rate()]))
# What: Show the peak rate of agent tasks. Why: the input to capacity planning.'''),
    md("""
About **94 runs in flight**, each holding state for 9 s, each partway through changing the world. A chat turn that
crashes is simply retried; an agent run that crashes after opening the dispute but before the SMS is **half done**.
That's why Lab 9 checkpoints every step.

## Part C · What changes from System Design
"""),
    code('''display(pd.DataFrame(bridge.WHAT_CHANGES))
# What: Show what changes when a chatbot becomes an agent. Why: each change is a new risk to design for.'''),
    md("""
## Part D · Asha's task, and where each part is taught
"""),
    code('''display(pd.DataFrame(bridge.journey()))
# What: Show the journey through the course's labs. Why: see where each risk is handled.'''),
    *playground("🌉 0 · From System Design to agents", "Compare the chatbot and the agent, and read the journey."),
    md("""
## Questions to take back
1. Which of our customer requests need something *done*, not just answered?
2. For each, what is the worst wrong action an agent could take, and who would notice?
3. How many tasks would run at once at our peak, and what happens to one that's half done when a server restarts?
"""),
    *quick_check(0),
]
