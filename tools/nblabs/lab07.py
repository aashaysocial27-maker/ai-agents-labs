"""Lab 7 · Remember: explicit memory (Agents 28), extraction (29), validation (30), conflicts (31), async writes (32),
consolidation (33)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "07_remember"

CELLS = [
    md(f"""
# Lab 7 · Remember

{colab_badge(NAME)}

**Time:** about 55 minutes · **Level:** intermediate · **Runs:** free, no key needed

After the reply, HelpDesk decides what to keep from today's chat. Asha gave a new phone number, asked to always be
texted, said she was annoyed, asked for Hindi replies, and pasted her **card number**. Some of that should be
remembered, some superseded, and one thing must never be stored.
"""),
    concept_header(7),
    md("## Setup"),
    code(SETUP),
    code('''from agentlab import checks, memory
# What: Load the course helpers: checks and memory tools. Why: this lab is about what gets saved after a conversation.'''),
    code('''for who, line in memory.TODAY_CHAT:
    # What: Go through today's chat line by line. Why: the source of anything new to remember.
    print(f"{who:6} {line}")   # What: Print who said it and what. Why: read it before deciding what to save.'''),
    md(f"""
## Part A · Extract, with evidence {concept_tag(29, 28)}

Each candidate memory carries the **quote** it came from, so it can be checked. A line that starts "remember that…"
is **explicit**: saved straight away, not left to the nightly job.
"""),
    code('''display(pd.DataFrame(memory.extract()))
# What: Show the facts pulled out of the chat. Why: candidates to remember, each with a type and confidence.'''),
    md(f"""
## Part B · Validate before saving {concept_tag(30)}

A fixed pipeline, **sensitive check first**: card numbers (they pass the Luhn checksum), PINs and passwords are never
stored. Then: is the quote really in the chat, is it lasting, is it new?
"""),
    code('''display(pd.DataFrame(memory.validate_all()))
# What: Show which facts pass validation. Why: never save a wrong phone number or a card number by mistake.
print("4111 1111 1111 1111 passes Luhn:", memory.luhn("4111 1111 1111 1111"))
# What: Print whether a test card number passes the Luhn check. Why: a cheap check that spots card numbers that must never be stored.'''),
    md(f"""
## Part C · When a new memory disagrees {concept_tag(31)}

Facts and preferences have **one current value** per attribute. A new phone number doesn't overwrite the old one; the
old one gets a `valid_until` and points to its replacement, so you can still see what was true and when.
"""),
    code('''r = memory.remember_today()   # What: Save today's facts. Why: so the next conversation starts informed.
for line in r["log"]:   # What: Go through the log. Why: see each save, update or refusal.
    print(line)   # What: Print each entry. Why: every change to memory must be traceable.
print("phone now:", r["phone now"], "· language now:", r["language now"])
# What: Print the phone number and language now saved. Why: check the updates landed.'''),
    md("""
"Forget my phone number" works the same way, plus a **tombstone**, so tomorrow's extraction can't quietly bring it
back:
"""),
    code('''s = memory.Store()   # What: Start a memory store. Why: to test forgetting.
s.forget("contact.phone")
# What: Forget the phone number, as the customer asked. Why: customers have the right to have data removed.
print(s.save(memory.extract()[2]))       # the new number, extracted again
# What: Try to save the same number again. Why: a forgotten fact mustn't creep back in.
print(s.log)   # What: Print the log. Why: proves the request was respected.'''),
    md(f"""
## Part D · In the background {concept_tag(32)}

Writing memories takes about 1.5 s (a small model and a database write). In line, Asha would wait for it, and a
failure would fail her reply. On a queue, she doesn't. At 12 jobs a second, how many workers?

**✏️ Exercise 1 · Utilisation.** Busy workers = jobs per second × seconds each (Little's law again); utilisation =
busy ÷ workers. Write `utilisation(jobs_per_second, seconds_each, workers)`, rounded to 3 places.
"""),
    code('''def utilisation(jobs_per_second, seconds_each, workers):
    # What: Define how busy the memory workers are. Why: saving runs in the background, and too few workers means a growing backlog.
    return round(jobs_per_second * seconds_each / workers, 3)
    # What: Jobs per second times seconds each, divided by workers. Why: above 1 the queue grows without end.

utilisation = checks.check_utilisation(utilisation)   # What: Check your function. Why: the number below depends on it.
print("24 workers:", utilisation(12, 1.5, 24))   # What: Print it for 24 workers. Why: check there's spare capacity.''',
         '''def utilisation(jobs_per_second, seconds_each, workers):
    # What: Define how busy the memory workers are. Why: saving runs in the background, and too few workers means a growing backlog.
    raise NotImplementedError   # ✏️ jobs × seconds ÷ workers
    # What: Your turn: work out how busy the workers are. Why: saving runs in the background, and too few workers means a growing backlog.

utilisation = checks.check_utilisation(utilisation)   # What: Check your function. Why: the number below depends on it.
print("24 workers:", utilisation(12, 1.5, 24))   # What: Print it for 24 workers. Why: check there's spare capacity.'''),
    code('''display(pd.DataFrame(memory.workers_table()))
# What: Show how busy the workers are for different numbers of them. Why: choose how many to run.
display(pd.DataFrame(memory.sync_vs_async()))
# What: Compare saving during the chat with saving afterwards. Why: saving afterwards keeps replies fast.
display(pd.DataFrame([memory.race(lock=False), memory.race(lock=True)]))
# What: Show two saves at once, without and with a lock. Why: without one, a save can overwrite another.'''),
    md("""
18 workers are exactly busy, so the queue grows forever; 24 run at 75%, and only 13% of jobs wait (for hundredths of a
second). Two jobs for the same customer at once can both save the same memory: a **per-user lock** fixes it.

## Part E · Tidy up at night """ + concept_tag(33) + """

Expire what stopped being true, fade old unimportant events, merge duplicates.
"""),
    code('''print(memory.consolidate())
# What: Merge and tidy what's remembered (consolidation). Why: stops memory filling up with duplicates and stale facts.'''),
    *playground("💾 7 · Remember", "Change the number of workers and switch the lock off."),
    md("""
## Questions to take back
1. What would we never want an agent to remember about a customer? Where is that rule enforced?
2. When a customer says "forget that", what actually happens in our systems?
3. Could a slow or failing background job ever delay a customer's reply?
"""),
    *quick_check(7),
]
