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
    code('''from agentlab import checks, memory, world'''),
    md(f"""
## Part A · What it knows about Asha {concept_tag(19)}

23 memories, each with a kind (fact, preference, event), an importance, and when it was true. In production these
are rows in Postgres with pgvector, and every query filters to one user.
"""),
    code('''display(pd.DataFrame(memory.MEMORIES)[["id", "text", "kind", "importance", "created", "valid_until"]])'''),
    md(f"""
## Part B · The three that matter {concept_tag(22)}

Score = **0.6 × relevance + 0.2 × freshness + 0.2 × importance**, where freshness halves every 180 days.
"""),
    code('''display(pd.DataFrame(memory.retrieve(world.ASHA, k=3)))'''),
    md("""
**✏️ Exercise 1 · The blended score.** Write `memory_score(relevance, age_days, importance, half_life=180)`, rounded
to 3 places. (Freshness: `0.5 ** (age_days / half_life)`.)
"""),
    code('''def memory_score(relevance, age_days, importance, half_life=180):
    return round(0.6 * relevance + 0.2 * 0.5 ** (age_days / half_life) + 0.2 * importance, 3)

memory_score = checks.check_memory_score(memory_score)
print(memory_score(0.71, 0, 0.97), "· freshness after 264 days:", round(0.5 ** (264 / 180), 2))''',
         '''def memory_score(relevance, age_days, importance, half_life=180):
    raise NotImplementedError   # ✏️ 0.6 × relevance + 0.2 × freshness + 0.2 × importance

memory_score = checks.check_memory_score(memory_score)
print(memory_score(0.71, 0, 0.97), "· freshness after 264 days:", round(0.5 ** (264 / 180), 2))'''),
    md("Why blend? Relevance alone puts a stale bit of chit-chat first:"),
    code('''display(pd.DataFrame(memory.weights_compare()))
display(pd.DataFrame(memory.recall_at_k()))'''),
    md(f"""
## Part C · Only what's still true {concept_tag(39)}

Each memory has **valid_from** and **valid_until**. Filter by validity *before* scoring, so the model never sees an
address she left in June.
"""),
    code('''display(pd.DataFrame(memory.time_aware_demo()))'''),
    md(f"""
## Part D · A customer it has never met {concept_tag(41)}

No memories: fall back to layered defaults, and ask **one** useful question at the end of the task, not ten at the
start.
"""),
    code('''display(pd.DataFrame(memory.DEFAULTS))
print(memory.cold_start(world.ASHA))'''),
    md(f"""
## Part E · Searching past conversations {concept_tag(40)}

Memories are short facts; sometimes the agent needs the **conversation** itself ("how did the last refund go?").
Keyword search and meaning search each rank the past chats; **reciprocal rank fusion** combines them.
"""),
    code('''display(pd.DataFrame(memory.history_search("last time a bill was taken twice")))'''),
    *playground("🔎 6 · Recall", "Try your own tasks; switch the validity filter off."),
    md("""
## Questions to take back
1. What do we already know about our customers that an agent could use, and where does it live?
2. When a fact about a customer changes, how does the old one stop being used?
3. What does our agent do with a customer it has never met?
"""),
    *quick_check(6),
]
