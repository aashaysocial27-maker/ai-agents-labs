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
    code('''# Load the course helpers: checks and memory tools.
#   Why: this lab is about what gets saved after a conversation.
from agentlab import checks, memory'''),
    code('''# Go through today's chat line by line.
#   Why: the source of anything new to remember.
for who, line in memory.TODAY_CHAT:
    # Print who said it and what.
    #   Why: read it before deciding what to save.
    print(f"{who:6} {line}")'''),
    md(f"""
## Part A · Extract, with evidence {concept_tag(20, 38)}

Each candidate memory carries the **quote** it came from, so it can be checked. A line that starts "remember that…"
is **explicit**: saved straight away, not left to the nightly job.
"""),
    code('''# Show the facts pulled out of the chat.
#   Why: candidates to remember, each with a type and confidence.
display(pd.DataFrame(memory.extract()))'''),
    md(f"""
## Part B · Validate before saving {concept_tag(42)}

A fixed pipeline, **sensitive check first**: card numbers (they pass the Luhn checksum), PINs and passwords are never
stored. Then: is the quote really in the chat, is it lasting, is it new?
"""),
    code('''# Show which facts pass validation.
#   Why: never save a wrong phone number or a card number by mistake.
display(pd.DataFrame(memory.validate_all()))
# Print whether a test card number passes the Luhn check.
#   Why: a cheap check that spots card numbers that must never be stored.
print("4111 1111 1111 1111 passes Luhn:", memory.luhn("4111 1111 1111 1111"))'''),
    md(f"""
## Part C · When a new memory disagrees {concept_tag(21)}

Facts and preferences have **one current value** per attribute. A new phone number doesn't overwrite the old one; the
old one gets a `valid_until` and points to its replacement, so you can still see what was true and when.
"""),
    code('''# Save today's facts.
#   Why: so the next conversation starts informed.
r = memory.remember_today()
# Go through the log.
#   Why: see each save, update or refusal.
for line in r["log"]:
    # Print each entry.
    #   Why: every change to memory must be traceable.
    print(line)
# Print the phone number and language now saved.
#   Why: check the updates landed.
print("phone now:", r["phone now"], "· language now:", r["language now"])'''),
    md("""
"Forget my phone number" works the same way, plus a **tombstone**, so tomorrow's extraction can't quietly bring it
back:
"""),
    code('''# Start a memory store.
#   Why: to test forgetting.
s = memory.Store()
# Forget the phone number, as the customer asked.
#   Why: customers have the right to have data removed.
s.forget("contact.phone")
# Try to save the same number again.
#   Why: a forgotten fact mustn't creep back in.
print(s.save(memory.extract()[2]))       # the new number, extracted again
# Print the log.
#   Why: proves the request was respected.
print(s.log)'''),
    md(f"""
## Part D · In the background {concept_tag(37)}

Writing memories takes about 1.5 s (a small model and a database write). In line, Asha would wait for it, and a
failure would fail her reply. On a queue, she doesn't. At 12 jobs a second, how many workers?

**✏️ Exercise 1 · Utilisation.** Busy workers = jobs per second × seconds each (Little's law again); utilisation =
busy ÷ workers. Write `utilisation(jobs_per_second, seconds_each, workers)`, rounded to 3 places.
"""),
    code('''# Define how busy the memory workers are.
#   Why: saving runs in the background, and too few workers means a growing backlog.
def utilisation(jobs_per_second, seconds_each, workers):
    # Jobs per second times seconds each, divided by workers.
    #   Why: above 1 the queue grows without end.
    return round(jobs_per_second * seconds_each / workers, 3)

# Check your function.
#   Why: the number below depends on it.
utilisation = checks.check_utilisation(utilisation)
# Print it for 24 workers.
#   Why: check there's spare capacity.
print("24 workers:", utilisation(12, 1.5, 24))''',
         '''# Define how busy the memory workers are.
#   Why: saving runs in the background, and too few workers means a growing backlog.
def utilisation(jobs_per_second, seconds_each, workers):
    # Your turn: work out how busy the workers are.
    #   Why: saving runs in the background, and too few workers means a growing backlog.
    raise NotImplementedError   # ✏️ jobs × seconds ÷ workers

# Check your function.
#   Why: the number below depends on it.
utilisation = checks.check_utilisation(utilisation)
# Print it for 24 workers.
#   Why: check there's spare capacity.
print("24 workers:", utilisation(12, 1.5, 24))'''),
    code('''# Show how busy the workers are for different numbers of them.
#   Why: choose how many to run.
display(pd.DataFrame(memory.workers_table()))
# Compare saving during the chat with saving afterwards.
#   Why: saving afterwards keeps replies fast.
display(pd.DataFrame(memory.sync_vs_async()))
# Show two saves at once, without and with a lock.
#   Why: without one, a save can overwrite another.
display(pd.DataFrame([memory.race(lock=False), memory.race(lock=True)]))'''),
    md("""
18 workers are exactly busy, so the queue grows forever; 24 run at 75%, and only 13% of jobs wait (for hundredths of a
second). Two jobs for the same customer at once can both save the same memory: a **per-user lock** fixes it.

## Part E · Tidy up at night """ + concept_tag(36) + """

Expire what stopped being true, fade old unimportant events, merge duplicates.
"""),
    code('''# Merge and tidy what's remembered (consolidation).
#   Why: stops memory filling up with duplicates and stale facts.
print(memory.consolidate())'''),
    *playground("💾 7 · Remember", "Change the number of workers and switch the lock off."),
    md("""
## Questions to take back
1. What would we never want an agent to remember about a customer? Where is that rule enforced?
2. When a customer says "forget that", what actually happens in our systems?
3. Could a slow or failing background job ever delay a customer's reply?
"""),
    *quick_check(7),
]
