"""Lab 3 · Connect: web search (Agents 9), external APIs (10), MCP vs API vs tool call (31), MCP servers (11), MCP
clients (12), agent skills (32)."""
from nbcommon import SETUP, code, colab_badge, concept_header, concept_tag, md, playground, quick_check

NAME = "03_connect"

CELLS = [
    md(f"""
# Lab 3 · Connect

{colab_badge(NAME)}

**Time:** about 60 minutes · **Level:** intermediate · **Runs:** free, no key needed

The agent needs more than the bank's own functions: the public web (is PowerCo having a billing problem?), a partner's
SMS API, and tools owned by other teams. This lab connects them safely, and shows why MCP turns 40 integrations into
13.
"""),
    concept_header(3),
    md("## Setup"),
    code(SETUP),
    code('''from agentlab import checks, connect
# What: Load the course helpers: checks and connection tools (web, queues, MCP, skills). Why: an agent is only as useful as the systems it can reach, and as safe as those connections.'''),
    md(f"""
## Part A · The web is data, not instructions {concept_tag(9)}

Three results come back for "PowerCo refund double charge". One is a forum post that tries to give orders to any AI
reading it. Without a wrapper, that text goes into the prompt as if the bank had written it.
"""),
    code('''for wrap in (False, True):
    # What: Test a planted instruction in a web page, without and with wrapping the text as data. Why: web pages can carry instructions aimed at the agent.
    display(pd.DataFrame([connect.injection_test(wrap)]))
    # What: Show whether the agent obeyed it. Why: wrapping helps the model treat it as information, not orders.
print(connect.search("PowerCo refund double charge", wrap=True)["prompt text"])
# What: Print how a wrapped search result looks in the prompt. Why: see the markers that separate data from instructions.'''),
    md("""
Wrapped, each result is labelled **untrusted**, the injection is removed and flagged, and money facts still come
only from core banking. Validation (Lab 2) would block a ₹50,000 dispute anyway: two layers, not one.

## Part B · A partner's API """ + concept_tag(10) + """

PowerCo has an outage and 9,000 customers ask for disputes in a minute. The SMS partner allows **50 texts a second**,
shared by every agent. A token bucket in one wrapper holds the line:
"""),
    code('''display(pd.DataFrame(connect.sms_queue()))
# What: Show text messages going through a queue. Why: a queue absorbs bursts so the SMS provider isn't overwhelmed.
print(connect.queue_peak())   # What: Print the queue's peak size. Why: tells you how big it must be.
print(connect.PARTNER_WRAPPER)
# What: Print the wrapper for a partner's system. Why: one clean interface hides the partner's quirks from the agent.'''),
    md(f"""
6,000 texts wait at 60 s and the queue empties at 180 s: slower, but nobody is refused and the partner never blocks
the bank.

## Part C · Tool call, API, MCP {concept_tag(31)}
"""),
    code('''display(pd.DataFrame(connect.WHAT_IS_WHAT))
# What: Show what each connection type is for. Why: pick the right one for each system.'''),
    md("""
**✏️ Exercise 1 · N × M vs N + M.** Five agent apps each need eight bank systems. Without MCP every app integrates
every system; with MCP each app writes one client and each system one server. Write `integrations(apps, systems,
with_mcp)`.
"""),
    code('''def integrations(apps, systems, with_mcp):
    # What: Define how many integrations must be built. Why: the effort and upkeep of connecting apps to systems.
    return apps + systems if with_mcp else apps * systems
    # What: Every app to every system directly, or each once to a shared standard (MCP). Why: a standard turns multiplication into addition.

integrations = checks.check_integrations(integrations)
# What: Check your function. Why: the numbers below depend on it.
print("direct:", integrations(5, 8, False), "· with MCP:", integrations(5, 8, True))
# What: Print both for 5 apps and 8 systems. Why: 40 versus 13 integrations to build and keep working.''',
         '''def integrations(apps, systems, with_mcp):
    # What: Define how many integrations must be built. Why: the effort and upkeep of connecting apps to systems.
    raise NotImplementedError   # ✏️ apps × systems, or apps + systems with MCP
    # What: Your turn: count the integrations with and without MCP. Why: a standard turns multiplication into addition.

integrations = checks.check_integrations(integrations)
# What: Check your function. Why: the numbers below depend on it.
print("direct:", integrations(5, 8, False), "· with MCP:", integrations(5, 8, True))
# What: Print both for 5 apps and 8 systems. Why: 40 versus 13 integrations to build and keep working.'''),
    md(f"""
## Part D · MCP servers {concept_tag(11)}

A server lists its tools (name, description, input schema) and runs them. Each is owned by the team that owns the
system. The ones here speak MCP's shape in-process; the cell after shows the same server with the real SDK.
"""),
    code('''srv = connect.servers()   # What: Start the course's pretend MCP servers. Why: to see the protocol at work.
print(srv["core-banking"].list_tools()["result"]["tools"][0])
# What: Print the first tool the core banking server offers. Why: each server describes its own tools.
print(srv["core-banking"].call_tool("find_debits", {"customer_id": "CUST-2231", "days": 7, "biller": "PowerCo"}))
# What: Call a tool to find Asha's recent PowerCo debits. Why: the same call works from any MCP client.
print(srv["policies"].add_tool("send_email"))      # clients hear the list changed
# What: Add a tool and print the change notice. Why: clients learn about new tools without a code change.
print(connect.MCP_SERVER_CODE)
# What: Print example code for an MCP server. Why: see how little it takes to build one.'''),
    md(f"""
## Part E · MCP clients {concept_tag(12)}

The client lives in the agent app: it connects to servers, names each tool `server__tool`, and shows each agent only
what it is **allowed**: default deny.
"""),
    code('''display(pd.DataFrame(connect.client_view()))
# What: Show which tools each client is allowed to see. Why: an agent should only see the tools its job needs.
print(connect.Client("disputes").call("core-banking__block_card", {"customer_id": "CUST-2231", "card_last4": "9921"}))
# What: Try to block a card from the disputes client. Why: it should be refused, because that tool isn't allowed there.'''),
    md(f"""
Fewer tools mean fewer tokens in every prompt and fewer wrong picks.

## Part F · Skills: know-how loaded when needed {concept_tag(32)}

Procedures (how to file a dispute correctly) live in versioned **skills**. The prompt carries only an index; the full
text is loaded when a task needs it.
"""),
    code('''display(pd.DataFrame(connect.skills_cost()))
# What: Compare the cost of loading every instruction up front with loading skills when needed. Why: loading only what's needed keeps every call cheaper.
print(connect.load_skill("file-a-dispute"))
# What: Print one skill's instructions. Why: see what gets loaded on demand.'''),
    *playground("🔌 3 · Connect", "Switch the untrusted wrapper off, and compare what each agent sees."),
    md("""
## Questions to take back
1. Where could text from outside (web, email, documents) reach our model as if it were instructions?
2. Which partner APIs have a limit shared across all our agents, and where is it enforced?
3. Which systems will more than one AI app need? Who would own their MCP servers?
"""),
    *quick_check(3),
]
