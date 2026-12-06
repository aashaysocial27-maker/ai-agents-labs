"""Lab 7 · Remember: explicit memory (Agents 38), extraction (20), validation (42), conflicts (21), async writes (37),
consolidation (36)."""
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
    code('''from agentlab import checks, memory'''),
    code('''for who, line in memory.TODAY_CHAT:
    print(f"{who:6} {line}")'''),
    md(f"""
## Part A · Extract, with evidence {concept_tag(20, 38)}

Each candidate memory carries the **quote** it came from, so it can be checked. A line that starts "remember that…"
is **explicit**: saved straight away, not left to the nightly job.
"""),
    code('''display(pd.DataFrame(memory.extract()))'''),
    md(f"""
## Part B · Validate before saving {concept_tag(42)}

A fixed pipeline, **sensitive check first**: card numbers (they pass the Luhn checksum), PINs and passwords are never
stored. Then: is the quote really in the chat, is it lasting, is it new?
"""),
    code('''display(pd.DataFrame(memory.validate_all()))
print("4111 1111 1111 1111 passes Luhn:", memory.luhn("4111 1111 1111 1111"))'''),
    md(f"""
## Part C · When a new memory disagrees {concept_tag(21)}

Facts and preferences have **one current value** per attribute. A new phone number doesn't overwrite the old one; the
old one gets a `valid_until` and points to its replacement, so you can still see what was true and when.
"""),
    code('''r = memory.remember_today()
for line in r["log"]:
    print(line)
print("phone now:", r["phone now"], "· language now:", r["language now"])'''),
    md("""
"Forget my phone number" works the same way, plus a **tombstone**, so tomorrow's extraction can't quietly bring it
back:
"""),
    code('''s = memory.Store()
s.forget("contact.phone")
print(s.save(memory.extract()[2]))       # the new number, extracted again
print(s.log)'''),
    md(f"""
## Part D · In the background {concept_tag(37)}

Writing memories takes about 1.5 s (a small model and a database write). In line, Asha would wait for it, and a
failure would fail her reply. On a queue, she doesn't. At 12 jobs a second, how many workers?

**✏️ Exercise 1 · Utilisation.** Busy workers = jobs per second × seconds each (Little's law again); utilisation =
busy ÷ workers. Write `utilisation(jobs_per_second, seconds_each, workers)`, rounded to 3 places.
"""),
    code('''def utilisation(jobs_per_second, seconds_each, workers):
    return round(jobs_per_second * seconds_each / workers, 3)

utilisation = checks.check_utilisation(utilisation)
print("24 workers:", utilisation(12, 1.5, 24))''',
         '''def utilisation(jobs_per_second, seconds_each, workers):
    raise NotImplementedError   # ✏️ jobs × seconds ÷ workers

utilisation = checks.check_utilisation(utilisation)
print("24 workers:", utilisation(12, 1.5, 24))'''),
    code('''display(pd.DataFrame(memory.workers_table()))
display(pd.DataFrame(memory.sync_vs_async()))
display(pd.DataFrame([memory.race(lock=False), memory.race(lock=True)]))'''),
    md("""
18 workers are exactly busy, so the queue grows forever; 24 run at 75%, and only 13% of jobs wait (for hundredths of a
second). Two jobs for the same customer at once can both save the same memory: a **per-user lock** fixes it.

## Part E · Tidy up at night """ + concept_tag(36) + """

Expire what stopped being true, fade old unimportant events, merge duplicates.
"""),
    code('''print(memory.consolidate())'''),
    *playground("💾 7 · Remember", "Change the number of workers and switch the lock off."),
    md("""
## Questions to take back
1. What would we never want an agent to remember about a customer? Where is that rule enforced?
2. When a customer says "forget that", what actually happens in our systems?
3. Could a slow or failing background job ever delay a customer's reply?
"""),
    *quick_check(7),
]
