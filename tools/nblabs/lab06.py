"""Lab 6 · Recall: long-term memory (Agents 19), cold start (41), memory retrieval (22), time-aware memory (39),
conversation history search (40)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "06_recall"

CELLS = [
    md(f"""
# Lab 6 · Recall

{colab_badge(NAME)}

**Time:** about 50 minutes · **Level:** intermediate · **Runs:** free, no key needed

HelpDesk has talked to Asha before. It knows she prefers a text to an email, that she pays PowerCo by autopay, that
she moved from Pune to Mumbai in July. This lab finds the **three** memories that matter for today's task, and only
memories that are still true.
"""),
    concept_header(6),
    md("## Setup"),
    code(SETUP),
    code('''from agentlab import checks, memory, world
# What: Load the course helpers: checks, memory tools and the bank's pretend world. Why: memory lets the agent remember customers between conversations.'''),
    md(f"""
## Part A · What it knows about Asha {concept_tag(19)}

23 memories, each with a kind (fact, preference, event), an importance, and when it was true. In production these
are rows in Postgres with pgvector, and every query filters to one user.
"""),
    code('''display(pd.DataFrame(memory.MEMORIES)[["id", "text", "kind", "importance", "created", "valid_until"]])
# What: Show everything remembered about Asha: text, kind, importance, when it was saved and until when it's valid. Why: memories must be relevant, current and allowed to expire.'''),
    md(f"""
## Part B · The three that matter {concept_tag(22)}

Score = **0.6 × relevance + 0.2 × freshness + 0.2 × importance**, where freshness halves every 180 days.
"""),
    code('''display(pd.DataFrame(memory.retrieve(world.ASHA, k=3)))
# What: Find the 3 memories most useful for Asha's message. Why: only the useful ones should go into the prompt.'''),
    md("""
**✏️ Exercise 1 · The blended score.** Write `memory_score(relevance, age_days, importance, half_life=180)`, rounded
to 3 places. (Freshness: `0.5 ** (age_days / half_life)`.)
"""),
    code('''def memory_score(relevance, age_days, importance, half_life=180):
    # What: Define a memory's score from relevance, age and importance. Why: decides which memories the agent sees.
    return round(0.6 * relevance + 0.2 * 0.5 ** (age_days / half_life) + 0.2 * importance, 3)
    # What: 60% relevance, 20% freshness (halving every 180 days), 20% importance. Why: old memories fade unless they matter.

memory_score = checks.check_memory_score(memory_score)
# What: Check your function. Why: the result below depends on it.
print(memory_score(0.71, 0, 0.97), "· freshness after 264 days:", round(0.5 ** (264 / 180), 2))
# What: Print one score, and how fresh a 264-day-old memory still is. Why: see the fading at work.''',
         '''def memory_score(relevance, age_days, importance, half_life=180):
    # What: Define a memory's score from relevance, age and importance. Why: decides which memories the agent sees.
    raise NotImplementedError   # ✏️ 0.6 × relevance + 0.2 × freshness + 0.2 × importance
    # What: Your turn: combine relevance, freshness and importance. Why: decides which memories the agent sees.

memory_score = checks.check_memory_score(memory_score)
# What: Check your function. Why: the result below depends on it.
print(memory_score(0.71, 0, 0.97), "· freshness after 264 days:", round(0.5 ** (264 / 180), 2))
# What: Print one score, and how fresh a 264-day-old memory still is. Why: see the fading at work.'''),
    md("Why blend? Relevance alone puts a stale bit of chit-chat first:"),
    code('''display(pd.DataFrame(memory.weights_compare()))
# What: Compare different weightings. Why: choose the balance from evidence.
display(pd.DataFrame(memory.recall_at_k()))
# What: Show how often the right memory is found in the top k. Why: a memory that isn't found can't help.'''),
    md(f"""
## Part C · Only what's still true {concept_tag(39)}

Each memory has **valid_from** and **valid_until**. Filter by validity *before* scoring, so the model never sees an
address she left in June.
"""),
    code('''display(pd.DataFrame(memory.time_aware_demo()))
# What: Show a memory that has expired being left out. Why: an out-of-date fact (an old address, a closed card) is worse than none.'''),
    md(f"""
## Part D · A customer it has never met {concept_tag(41)}

No memories: fall back to layered defaults, and ask **one** useful question at the end of the task, not ten at the
start.
"""),
    code('''display(pd.DataFrame(memory.DEFAULTS))
# What: Show the defaults used when nothing is remembered. Why: new customers still need a sensible start.
print(memory.cold_start(world.ASHA))
# What: Print what the agent knows about Asha on a first visit (cold start). Why: it must work well without memories too.'''),
    md(f"""
## Part E · Searching past conversations {concept_tag(40)}

Memories are short facts; sometimes the agent needs the **conversation** itself ("how did the last refund go?").
Keyword search and meaning search each rank the past chats; **reciprocal rank fusion** combines them.
"""),
    code('''display(pd.DataFrame(memory.history_search("last time a bill was taken twice")))
# What: Search past conversations for an earlier double charge. Why: history helps spot repeat problems.'''),
    *playground("🔎 6 · Recall", "Try your own tasks; switch the validity filter off."),
    md("""
## Questions to take back
1. What do we already know about our customers that an agent could use, and where does it live?
2. When a fact about a customer changes, how does the old one stop being used?
3. What does our agent do with a customer it has never met?
"""),
    *quick_check(6),
]
