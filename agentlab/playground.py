"""The AI Agents Playground: one customer's task, end to end. Switch a harness part off and watch what breaks.

    from agentlab.playground import launch
    launch()            # in Colab: prints a public link to share; elsewhere http://127.0.0.1:7860

Tabs follow the nine steps of the AI Agents decks, plus Lab 0 and the capstone. Each tab names the Agents concepts
it covers and links (one line each) only the earlier LLM, RAG and System Design concepts it uses: no re-teaching.
"""
from __future__ import annotations

import json
import os
import sys
import warnings

import pandas as pd

from llmlab import keys, models, providers

from . import agent, bridge, capstone, concepts, connect, context, memory, production, team, tooling, understand, world

warnings.filterwarnings("ignore", message=".*IProgress not found.*")
CSS = ".gradio-container {max-width: 1250px !important}"


def _df(rows) -> pd.DataFrame:
    return pd.DataFrame(rows) if rows else pd.DataFrame({"": ["(nothing)"]})


def _err(e: Exception) -> str:
    return f"⚠️ {type(e).__name__}: {e}"


def header(lab: int) -> str:
    title, q, ids, _ = concepts.LABS[lab]
    col = concepts.LAB_COLOURS[lab]
    chips_ = "".join(f"<span style='font:600 11px system-ui;padding:1px 6px;border-radius:8px;background:{col};"
                     f"color:white;margin-right:4px'>Agents {i} · {concepts.CONCEPTS[i][0]}</span>" for i in ids)
    return (f"<div style='font:600 15px system-ui'>Step {lab} · {title} <i style='font-weight:400;color:#555'>"
            f"{q}</i></div><div>{chips_}</div>")


def back(*ids: int) -> str:
    """The back-link box for a tab: only the earlier concepts these Agents concepts use."""
    return concepts.back_box(*ids) or "> Nothing from earlier tracks here: these concepts are new."


def chips(*refs: str) -> str:
    """Inline links to earlier concepts, e.g. chips('LLM 17', 'SD 20')."""
    out = []
    for r in refs:
        track, cid = r.split()
        out.append(concepts.chip(track, int(cid)))
    return "".join(out)


# ------------------------------------------------------------------ views (plain functions: tested without a browser)
def bridge_view():
    return _df(bridge.chatbot_vs_agent()), _df([bridge.peak_agent_rate()]), _df(bridge.journey()), \
        _df(bridge.WHAT_CHANGES)


def understand_view(message, calibrated):
    t = understand.CALIBRATED_T if calibrated else understand.RAW_T
    c = understand.classify(message, t)
    info = (f"**{c['intent']}** at **{c['confidence']:.2f}** → **{c['band']}**, route: **{c['route']}** · slots: "
            f"`{json.dumps(c['slots'], ensure_ascii=False)}`")
    return info, _df(understand.calibration()), _df(understand.BANDS), _df(understand.route_table()), \
        _df(understand.compare_routing())


def tools_view(tool, args_json, idempotent, sent_before_timeout):
    try:
        args = json.loads(args_json)
        checks = _df(tooling.validate(tool, args))
    except Exception as e:
        checks = _df([{"error": _err(e)}])
    wf = tooling.workflow(bool(idempotent), bool(sent_before_timeout))
    info = f"**Texts Asha got: {wf['texts Asha got']}** ({wf['idempotency key']})"
    return (_df(tooling.design_compare()), _df(tooling.design_trace()), checks, _df(tooling.validation_table()),
            _df(tooling.repair_ladder()), info, _df(wf.get("log", [])))


def connect_view(query, wrap, agent_name):
    s = connect.search(query, bool(wrap))
    c = connect.Client(agent_name)
    tools_seen = _df([{"namespaced tool": t} for t in c.list_tools()])
    return (s["prompt text"][:1500], _df([connect.injection_test(bool(wrap))]), _df(connect.sms_queue()),
            _df([connect.integrations()]), tools_seen, _df(connect.client_view()), _df(connect.skills_cost()))


def loop_view(driver, parallel, validate, cache, reflect, limits_on, broken, session=None):
    w = world.World(broken=("search_policy",) if broken else ())
    lim = agent.Limits(max_usd=1.0) if limits_on else agent.Limits.none()
    try:
        r = agent.run(driver, parallel=bool(parallel), validate=bool(validate), cache=bool(cache),
                      reflect=bool(reflect), limits=lim, w=w, session=session)
    except Exception as e:
        return _err(e), _df([]), _df([]), "", _df([])
    g = agent.goal_check(r)
    info = (f"**{r.driver}** · stopped: **{r.stopped}** · task done (checked in code): "
            f"**{'✅' if g['task done'] else '❌'}**")
    return (info, _df(agent.trace(r)), _df([agent.summary(r)]), f"**Reply:** {r.reply}",
            _df([{"check": k, "ok": v} for k, v in g.items()]))


def plan_view():
    return _df([agent.critical_path()]), _df([agent.parallel_time()]), _df(agent.loop_tokens()), _df(agent.growth())


def context_view(order, everything, clear_after, keep_ids, at):
    b = context.build(order=order, include_everything=bool(everything),
                      budget=10 ** 6 if everything else context.BUDGET)
    info = (f"**{b['total']:,} tokens** of {context.BUDGET:,} · cacheable prefix **{b['prefix that can be cached']:,}**"
            + (f" · dropped: {', '.join(b['dropped'])}" if b["dropped"] else ""))
    comp = _df(context.compaction(keep_ids=bool(keep_ids), at=float(at)))
    return (info, _df(b["rows"]), _df(context.compare_orders()),
            _df(context.thread(clear_after=int(clear_after) if clear_after else None)), comp)


def recall_view(task, time_aware, query):
    return (_df(memory.retrieve(task, k=5, time_aware=bool(time_aware))), _df(memory.weights_compare()),
            _df(memory.time_aware_demo()), _df([memory.cold_start(task)]), _df(memory.history_search(query)))


def remember_view(workers, lock):
    r = memory.remember_today()
    return (_df(memory.extract()), _df(memory.validate_all()), _df([{"log": x} for x in r["log"]]),
            _df(memory.workers_table(counts=tuple(sorted({18, 20, 24, 30, int(workers)})))),
            _df([memory.race(bool(lock))]), _df([memory.consolidate()]))


def team_view(rumour, workers, split_by, case, max_handoffs, slow):
    s = team.fact_sheet(bool(rumour))
    w = team.write(s)
    mh = None if int(max_handoffs) == 0 else int(max_handoffs)
    path = team.route(case, mh, new_info_rule=mh is not None)
    a = team.a2a_check(slow=bool(slow))
    return (_df(s["facts"]), f"**Reply:** {w['reply']}\n\n**SMS ({w['sms characters']} characters):** {w['sms']}",
            _df([team.orchestrate(int(workers), by=split_by)]), _df(team.workers_table()),
            " → ".join(path), _df([team.note_vs_history()]), _df(a["steps"]),
            f"**Outcome:** {a['outcome']} after {a['total seconds']} s")


def production_view(amount, decision):
    return (_df(production.harness_ablation()), _df(production.ladder_table()), _df(production.rerun_noise()),
            _df(production.crash_and_resume()), _df([production.approval_demo(int(amount), decision == "approve")]),
            _df([production.reviewers()]), _df(production.storage()), _df(production.FRAMEWORKS))


LEVERS = ["prompt_cache", "parallel_lookups", "checkpoints", "reflection", "writer_split", "route_with_code"]


def design_view(picked, messages_per_day, recommendation):
    on = set(picked or [])
    d = capstone.Design(**{lv: lv in on for lv in LEVERS}, messages_per_day=int(messages_per_day))
    c = capstone.compare(d)
    ok = "✅ within" if c["in budget (≤ 12 s, ≤ 6¢)"] else "❌ over"
    md = (f"### Your Disputes agent\n**{ok} the task budget** (≤ 12 s, ≤ 6¢): {c['task seconds (yours)']} s, "
          f"{c['task ¢ (yours)']}¢ a task (deck: {c['task seconds (deck)']} s, {c['task ¢ (deck)']}¢).\n\n"
          f"**${c['$ a day (yours)']:,} a day** (deck: ${c['$ a day (deck)']:,}); about "
          f"{c['runs in flight at peak']} runs in flight at peak.\n\n"
          + (f"**Recommendation:** {recommendation}" if recommendation else ""))
    return md, _df(capstone.budget(d)), _df(capstone.plan(d)), _df(capstone.decisions())


def build_ui():
    import gradio as gr

    model_choices = [("offline (rules, free)", "offline")] + [(m.label, m.key) for m in models.MODELS.values()
                                                              if m.provider == "claude"]
    with gr.Blocks(title="AI Agents Playground") as demo:
        gr.HTML('<div style="font:700 24px system-ui;margin:4px 0">🤖 AI Agents Playground</div>'
                '<div style="font:14px system-ui;color:#4b5563">ExampleBank\'s Disputes agent and one task: Asha, '
                '3 Dec, 10:20, "PowerCo took my electricity bill twice." Switch a harness part off and watch what '
                'breaks. Concepts are numbered as in the AI Agents decks; "LLM n", "RAG n" and "SD n" link back to '
                'the earlier tracks.</div>')
        status = gr.Markdown(f"**Answering now:** {providers.mode()}")
        session = gr.State({})
        with gr.Accordion("🔑 API keys (optional): Claude, OpenAI, Gemini, Grok", open=False):
            gr.Markdown("Keys typed here stay in **this browser tab only**, in memory. Everything runs free offline "
                        "with a rules-based policy in place of the model. With a Claude key, pick a Claude model in "
                        "Step 4 and Claude itself chooses the tools (the harness still validates, retries and stops).")
            with gr.Row():
                boxes = {p: gr.Textbox(type="password", label=f"{keys.PROVIDERS[p][2]} key") for p in keys.PROVIDERS}
            use = gr.Button("Use these keys", variant="primary")

            def apply_keys(sess, *vals):
                sess = dict(sess or {})
                for p, v in zip(keys.PROVIDERS, vals):
                    if v and v.strip():
                        sess[p] = v.strip()
                return sess, f"**Answering now:** {providers.mode(sess)}"
            use.click(apply_keys, [session, *boxes.values()], [session, status])
        with gr.Accordion("🗺️ Bridge map: the 43 Agents concepts and the earlier concepts they build on", open=False):
            gr.HTML(concepts.map_html())
            gr.Markdown(concepts.bridge_table())

        with gr.Tab("🌉 0 · From System Design to agents"):
            gr.Markdown(f"**Lab 0.** Asha's message: *{world.ASHA}*")
            b0 = gr.Button("Answer it vs do it", variant="primary")
            c0 = gr.Dataframe(label="Last track's HelpDesk vs this track's agent", wrap=True)
            r0 = gr.Dataframe(label="Little's law: runs in flight at peak", wrap=True)
            j0 = gr.Dataframe(label="Asha's task, and the lab that teaches each part", wrap=True)
            w0 = gr.Dataframe(label="What changes from System Design", wrap=True)
            b0.click(bridge_view, None, [c0, r0, j0, w0])

        with gr.Tab("🎯 1 · Understand"):
            gr.HTML(header(1))
            gr.Markdown(back(1, 2))
            with gr.Row():
                um = gr.Textbox(world.ASHA, label="Customer message", scale=3)
                uc = gr.Checkbox(True, label="Calibrated (temperature scaling)", scale=1)
            ub = gr.Button("Classify and route", variant="primary")
            ui = gr.Markdown()
            with gr.Row():
                ucal = gr.Dataframe(label="48 test messages: raw vs calibrated", wrap=True)
                uband = gr.Dataframe(label="Act / confirm / ask on 1 M messages", wrap=True)
            ur = gr.Dataframe(label="Route table: code, one call, agent, ask", wrap=True)
            uco = gr.Dataframe(label="Everything to the agent vs routed", wrap=True)
            ub.click(understand_view, [um, uc], [ui, ucal, uband, ur, uco])

        with gr.Tab("🔧 2 · Use tools"):
            gr.HTML(header(2))
            gr.Markdown(back(3, 4, 5, 6, 7))
            tdc = gr.Dataframe(label="Tool design (4): does the model pick the right tool?", wrap=True)
            tdt = gr.Dataframe(label="Step by step, with the badly designed tools", wrap=True)
            with gr.Row():
                tt = gr.Dropdown(list(world.TOOLS), value="create_dispute", label="Tool")
                ta = gr.Textbox(json.dumps({"customer_id": world.CUSTOMER, "transaction_id": "T-5531",
                                            "reason": "duplicate_payment", "idempotency_key": "CUST-2231:T-5531"}),
                                label="Arguments (JSON)", scale=3)
            with gr.Row():
                ti = gr.Checkbox(True, label="Same idempotency key on retry (7)")
                ts = gr.Checkbox(True, label="The SMS went out before the timeout")
            tb = gr.Button("Validate and run the workflow", variant="primary")
            tv = gr.Dataframe(label="Validation (5): schema → authorisation → business rules → key", wrap=True)
            tvt = gr.Dataframe(label="What the agent tried at 10:20", wrap=True)
            tr = gr.Dataframe(label="Fallback ladder for bad model output (6)", wrap=True)
            twi = gr.Markdown()
            tw = gr.Dataframe(label="send_sms times out; the harness retries", wrap=True)
            tb.click(tools_view, [tt, ta, ti, ts], [tdc, tdt, tv, tvt, tr, twi, tw])

        with gr.Tab("🔌 3 · Connect"):
            gr.HTML(header(3))
            gr.Markdown(back(8, 9, 10, 11, 12, 13))
            with gr.Row():
                cq = gr.Textbox("PowerCo refund double charge", label="Web search")
                cw = gr.Checkbox(True, label="Wrap results as untrusted data (8)")
                ca = gr.Dropdown(list(connect.ALLOW), value="disputes", label="Agent (MCP allow-list, 12)")
            cb = gr.Button("Run", variant="primary")
            cp = gr.Textbox(label="What goes into the prompt", lines=8)
            ci = gr.Dataframe(label="Prompt injection test", wrap=True)
            with gr.Row():
                cs = gr.Dataframe(label="9,000 texts against the partner's 50/s limit (9)")
                cn = gr.Dataframe(label="N × M vs N + M (10)", wrap=True)
            with gr.Row():
                ct = gr.Dataframe(label="Tools this agent sees (11, 12)", wrap=True)
                cv = gr.Dataframe(label="Per agent", wrap=True)
            ck = gr.Dataframe(label="Skills (13): tokens per turn", wrap=True)
            cb.click(connect_view, [cq, cw, ca], [cp, ci, cs, cn, ct, cv, ck])

        with gr.Tab("🔁 4 · Loop & plan"):
            gr.HTML(header(4))
            gr.Markdown(back(14, 15, 16, 17, 18, 19))
            with gr.Row():
                ld = gr.Dropdown(model_choices, value="offline", label="Who chooses the tools")
                lp = gr.Checkbox(True, label="Parallel lookups (17)")
                lv = gr.Checkbox(True, label="Validation (5)")
                lc = gr.Checkbox(True, label="Prompt cache")
                lr = gr.Checkbox(True, label="Reflection (18)")
                ll = gr.Checkbox(True, label="Limits (19)")
                lbk = gr.Checkbox(False, label="Policy search is down")
            lb = gr.Button("Run Asha's task", variant="primary")
            li = gr.Markdown()
            lt = gr.Dataframe(label="Think → act → observe (14, 15)", wrap=True)
            ls = gr.Dataframe(label="Summary", wrap=True)
            lrep = gr.Markdown()
            lg = gr.Dataframe(label="Goal check, in code", wrap=True)
            lb.click(loop_view, [ld, lp, lv, lc, lr, ll, lbk, session], [li, lt, ls, lrep, lg])
            gr.HTML(f"<div style='font:13px system-ui'>Why the loop costs what it does: every turn re-sends the "
                    f"prompt{chips('LLM 13', 'LLM 17')}</div>")
            pb = gr.Button("Plan and cost")
            with gr.Row():
                pc = gr.Dataframe(label="Planning (16): critical path", wrap=True)
                pp = gr.Dataframe(label="Lookups: parallel vs one after another", wrap=True)
            with gr.Row():
                pt = gr.Dataframe(label="Tokens turn by turn")
                pg = gr.Dataframe(label="Cost grows with the square of the turns")
            pb.click(plan_view, None, [pc, pp, pt, pg])

        with gr.Tab("🪟 5 · Context"):
            gr.HTML(header(5))
            gr.Markdown(back(20, 21, 22))
            with gr.Row():
                xo = gr.Radio(["stable first", "changing first"], value="stable first", label="Order (20)")
                xe = gr.Checkbox(False, label="Put in everything we have")
                xc = gr.Slider(0, 6, 3, step=1, label="Clear tool results after n turns (18; 0 = never)")
                xk = gr.Checkbox(True, label="Compaction keeps every id (22)")
                xa = gr.Slider(0.5, 1.0, 0.7, step=0.05, label="Compact at (share of the window)")
            xb = gr.Button("Build the window", variant="primary")
            xi = gr.Markdown()
            with gr.Row():
                xr = gr.Dataframe(label="Asha's 4th turn, in order", wrap=True)
                xcmp = gr.Dataframe(label="Three ways to fill the window", wrap=True)
            xt = gr.Dataframe(label="Short-term memory: the thread turn by turn")
            xcp = gr.Dataframe(label="A 60-step Business task: compaction", wrap=True)
            xb.click(context_view, [xo, xe, xc, xk, xa], [xi, xr, xcmp, xt, xcp])

        with gr.Tab("🔎 6 · Recall"):
            gr.HTML(header(6))
            gr.Markdown(back(23, 24, 25, 26, 27))
            with gr.Row():
                rt = gr.Textbox("Which city should we send the new card to?", label="Task", scale=2)
                ra = gr.Checkbox(True, label="Time-aware (26)")
                rq = gr.Textbox("last time a bill was taken twice", label="History search (27)", scale=2)
            rb = gr.Button("Recall", variant="primary")
            rr = gr.Dataframe(label="Top memories: 0.6 relevance + 0.2 freshness + 0.2 importance (25)", wrap=True)
            rw = gr.Dataframe(label="Relevance alone vs the blend", wrap=True)
            with gr.Row():
                rv = gr.Dataframe(label="Validity filter", wrap=True)
                rc = gr.Dataframe(label="Cold start (24)", wrap=True)
            rh = gr.Dataframe(label="Past conversations: keyword + meaning, fused (RRF)", wrap=True)
            rb.click(recall_view, [rt, ra, rq], [rr, rw, rv, rc, rh])

        with gr.Tab("💾 7 · Remember"):
            gr.HTML(header(7))
            gr.Markdown(back(28, 29, 30, 31, 32, 33))
            with gr.Row():
                mw = gr.Slider(18, 40, 24, step=1, label="Memory workers (32)")
                ml = gr.Checkbox(True, label="Per-user lock")
            mb = gr.Button("Remember today's chat", variant="primary")
            with gr.Row():
                me = gr.Dataframe(label="Extracted, with evidence (29)", wrap=True)
                mv = gr.Dataframe(label="Validated before saving (30)", wrap=True)
            mlog = gr.Dataframe(label="Saved, superseded, rejected (28, 31)", wrap=True)
            with gr.Row():
                mq = gr.Dataframe(label="12 jobs a second × 1.5 s", wrap=True)
                mr = gr.Dataframe(label="Two jobs at once", wrap=True)
            mc = gr.Dataframe(label="Nightly consolidation (33)", wrap=True)
            mb.click(remember_view, [mw, ml], [me, mv, mlog, mq, mr, mc])

        with gr.Tab("🤝 8 · Team up"):
            gr.HTML(header(8))
            gr.Markdown(back(34, 35, 36, 37))
            with gr.Row():
                ar = gr.Checkbox(True, label="Researcher saw a forum post ('3 days')")
                aw = gr.Slider(1, 8, 4, step=1, label="Workers (35)")
                asb = gr.Radio(["id", "date"], value="id", label="Split by")
            with gr.Row():
                ac = gr.Dropdown(["duplicate bill", "card fraud worded as a dispute"], value="card fraud worded as "
                                 "a dispute", label="Handoff case (36)")
                am = gr.Slider(0, 5, 3, step=1, label="Max handoffs (0 = no guardrails)")
                asl = gr.Checkbox(False, label="PowerCo's agent is slow (12 s)")
            ab = gr.Button("Run", variant="primary")
            with gr.Row():
                af = gr.Dataframe(label="Fact sheet (34)", wrap=True)
                awr = gr.Markdown()
            with gr.Row():
                ao = gr.Dataframe(label="40 supplier payments", wrap=True)
                awt = gr.Dataframe(label="Time vs workers")
            ap = gr.Markdown()
            an = gr.Dataframe(label="Handoff note vs full history", wrap=True)
            aa = gr.Dataframe(label="A2A with PowerCo's agent (37)", wrap=True)
            aout = gr.Markdown()
            ab.click(team_view, [ar, aw, asb, ac, am, asl], [af, awr, ao, awt, ap, an, aa, aout])

        with gr.Tab("🏭 9 · Production"):
            gr.HTML(header(9))
            gr.Markdown(back(38, 39, 40, 41, 42, 43))
            with gr.Row():
                pa = gr.Slider(500, 45_000, 7_800, step=100, label="Duplicate amount (₹)")
                pd_ = gr.Radio(["approve", "decline"], value="approve", label="Priya")
            pbtn = gr.Button("Run (takes a few seconds)", variant="primary")
            ph = gr.Dataframe(label="Harness ablation (38): same model, one part off at a time", wrap=True)
            with gr.Row():
                pl = gr.Dataframe(label="Eval ladder, 200 tasks", wrap=True)
                pn = gr.Dataframe(label="Same harness, 5 runs")
            pcr = gr.Dataframe(label="Crash right after the SMS (41)", wrap=True)
            with gr.Row():
                pap = gr.Dataframe(label="Human in the loop (42)", wrap=True)
                prv = gr.Dataframe(label="Reviewers", wrap=True)
            pst = gr.Dataframe(label="Checkpoint storage (43)", wrap=True)
            pfw = gr.Dataframe(label="Plain loop vs Agents SDK vs LangGraph (39, 40)", wrap=True)
            pbtn.click(production_view, [pa, pd_], [ph, pl, pn, pcr, pap, prv, pst, pfw])

        with gr.Tab("🏁 Capstone · Your design"):
            gr.Markdown("Pick your levers. Asha's task budget (≤ 12 s, ≤ 6¢) and the daily plan run on your design.")
            cl = gr.CheckboxGroup(LEVERS, value=LEVERS, label="Levers")
            cmd = gr.Number(1_000_000, label="Customer messages a day", precision=0)
            cr = gr.Textbox("", label="Your recommendation, in one sentence")
            cbtn = gr.Button("Evaluate my design", variant="primary")
            co = gr.Markdown()
            with gr.Row():
                cbud = gr.Dataframe(label="Asha's task, stage by stage", wrap=True)
                cpl = gr.Dataframe(label="$ a day", wrap=True)
            cdec = gr.Dataframe(label="Decision register: 43 decisions", wrap=True)
            cbtn.click(design_view, [cl, cmd, cr], [co, cbud, cpl, cdec])
        gr.Markdown("<sub>ExampleBank, Asha, PowerCo and every number are invented for teaching. The simulators use "
                    "the decks' illustrative numbers: they show the direction and size of each effect, not "
                    "production measurements.</sub>")
    return demo


def launch(share: bool | None = None, port: int | None = None, password: str | None = None, **kw):
    """Start the playground. In Colab, share=True by default and a public link is printed."""
    import gradio as gr
    demo = build_ui()
    if os.environ.get("LLMLAB_NO_LAUNCH") == "1":        # CI: build the app to test it, don't serve it
        print("Playground built (not launched: LLMLAB_NO_LAUNCH=1).")
        return demo
    if share is None:
        share = "google.colab" in sys.modules
    auth = ("learner", password) if password else None
    from llmlab.guide import HEAD
    demo.launch(share=share, server_port=port, auth=auth, prevent_thread_lock=True, css=CSS, head=HEAD,
                theme=gr.themes.Soft(), quiet=True, **kw)
    if not share:
        print(f"Playground running at http://127.0.0.1:{port or os.environ.get('GRADIO_SERVER_PORT', 7860)}")
    return demo
