"""Lab 2 · Use tools: tool calling (Agents 1), tool design (3), validation (30), fallback for bad model output (8),
tool execution workflows (2)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "02_use_tools"

CELLS = [
    md(f"""
# Lab 2 · Use tools

{colab_badge(NAME)}

**Time:** about 60 minutes · **Level:** beginner to intermediate · **Runs:** free, no key needed

A model can't open a dispute. It can only **ask your code** to, in a structured way, and read what comes back. This
lab is about everything between the ask and the action: tools the model picks correctly, checks before anything runs,
a plan for broken output, and retries that never text Asha twice.
"""),
    concept_header(2),
    md("## Setup"),
    code(SETUP),
    code('''import json   # What: Load the tool that reads and writes JSON. Why: tool calls are sent as JSON.
from agentlab import checks, tooling, world
# What: Load the course helpers: checks, tool tools and the bank's pretend world. Why: they let you design and test tools safely.'''),
    md(f"""
## Part A · One tool call {concept_tag(1)}

Instead of text, the model returns a **tool_use** block: a tool name and JSON input. Your harness runs the function
and sends back a **tool_result** with the same id. The model never touches the bank's systems itself.
"""),
    code('''print(json.dumps(tooling.one_call(), indent=2, ensure_ascii=False)[:1200])
# What: Print one tool call and its result, nicely laid out. Why: see exactly what the model asks for and what it gets back.'''),
    md(f"""
## Part B · Tools the model picks correctly {concept_tag(3)}

The model chooses tools by reading their **names and descriptions**. Ten steps of Asha's task, and two sets of the
same five tools: vague (`lookup`, `do_action`, `get_info`, …) and well designed (`find_debits`, `create_dispute`, …).
The picker here matches words, a crude stand-in for a model, but it fails the same way a model does.
"""),
    code('''display(pd.DataFrame(tooling.design_compare()))
# What: Compare tool designs: many small tools versus a few clear ones. Why: clear names and fields mean fewer wrong calls.
display(pd.DataFrame(tooling.design_trace()))
# What: Show the steps each design took. Why: see where a poor design goes wrong.'''),
    md("""
With vague tools it gets **2 of 10** right; with clear names, narrow inputs and descriptions that say *when* to use
the tool, **10 of 10**. Review tools like an API: they are one.

## Part C · Check every call before it runs """ + concept_tag(30) + """

Four checks, in order: **schema** (right fields and types), **authorisation** (this session's customer only),
**business rules** (e.g. dispute the *later* of two duplicates; nothing over ₹5,000 without a person), and an
**idempotency key** for anything with a side effect. A failed check returns an error that tells the model how to fix
the call.
"""),
    code('''display(pd.DataFrame(tooling.validation_table()))
# What: Show which bad tool calls validation catches. Why: check every call before it touches the bank's systems.'''),
    md("""
**✏️ Exercise 1 · An idempotency key.** The same dispute must always get the same key, so a retry is recognised as a
repeat. Write `dispute_key(customer_id, transaction_id)` returning `"<customer_id>:<transaction_id>"`: nothing random,
no time.
"""),
    code('''def dispute_key(customer_id, transaction_id):
    # What: Define the idempotency key for a dispute. Why: if the agent retries, the same dispute mustn't be opened twice.
    return f"{customer_id}:{transaction_id}"
    # What: The customer and the transaction together. Why: one dispute per payment per customer.

dispute_key = checks.check_dispute_key(dispute_key)
# What: Check your function. Why: the workflow below depends on it.
print(dispute_key(world.CUSTOMER, "T-5532"))   # What: Print Asha's key. Why: see what it looks like.''',
         '''def dispute_key(customer_id, transaction_id):
    # What: Define the idempotency key for a dispute. Why: if the agent retries, the same dispute mustn't be opened twice.
    raise NotImplementedError   # ✏️ "<customer_id>:<transaction_id>"
    # What: Your turn: build the key from the customer and the transaction. Why: if the agent retries, the same dispute mustn't be opened twice.

dispute_key = checks.check_dispute_key(dispute_key)
# What: Check your function. Why: the workflow below depends on it.
print(dispute_key(world.CUSTOMER, "T-5532"))   # What: Print Asha's key. Why: see what it looks like.'''),
    md(f"""
## Part D · When the model's output is broken {concept_tag(8)}

Structured output fails in a handful of ways: a code fence around the JSON, a trailing comma, cut off at the token
limit, empty, or unsafe. A **ladder** tries the cheapest fix first: use it as is → fix it in code → ask again → a
stronger model → a safe template. The customer always gets a safe answer.
"""),
    code('''display(pd.DataFrame(tooling.repair_ladder()))
# What: Show the steps for repairing a failed tool call, from retry to handing to a person. Why: failures are normal; the response must be planned.'''),
    md(f"""
## Part E · Retries that don't double up {concept_tag(2)}

At 10:20 the SMS gateway **times out after sending the text**: the worst kind, because the harness can't tell. It
waits (backoff with full jitter) and retries. With the same idempotency key, the gateway sees a repeat; with a new key
each try, Asha gets two texts.
"""),
    code('''for idem in (True, False):
    # What: Run the workflow with and without an idempotency key. Why: see what happens when a timeout causes a retry.
    w = tooling.workflow(idempotent=idem, sent_before_timeout=True)
    # What: Simulate a text sent just before a timeout. Why: the case where retries cause duplicates.
    print(f"key {w['idempotency key']:18} texts Asha got: {w['texts Asha got']}")
    # What: Print how many texts Asha got. Why: duplicates confuse and annoy customers.
    display(pd.DataFrame(w["log"]))   # What: Show the log. Why: see the retry and its effect.
print(tooling.failure_rate())   # What: Print how often tool calls fail. Why: shows why retries and keys are needed.'''),
    md("""
Two tries turn a 3% failure into 0.09%, **if failures are independent**. In an outage they aren't, and retries just
add load (the SD track's breaker); a durable **outbox** finishes the work later.
"""),
    *playground("🔧 2 · Use tools", "Edit a tool call's JSON and see which check stops it; switch the key off."),
    md("""
## Questions to take back
1. Which actions could our agent take that we couldn't undo? What checks run before each?
2. Does every side effect (payment, message, ticket) carry a key that makes a retry safe?
3. When the model's output is unusable, what does the customer see?
"""),
    *quick_check(2),
]
