"""The agent, its harness, the lessons the notebooks teach, the back-links, the exercise checks and the playground,
all offline."""
import os

os.environ.setdefault("LLMLAB_OFFLINE", "1")
os.environ["LLMLAB_NO_PROMPT"] = "1"
os.environ["LLMLAB_NO_LAUNCH"] = "1"

import inspect  # noqa: E402
import json  # noqa: E402

from agentlab import (agent, bridge, capstone, checks, concepts, connect, context, memory, production,  # noqa: E402
                      quiz, team, tooling, understand, world)


# ------------------------------------------------------------------ the course itself
def test_concepts_and_back_links():
    concepts.check()
    assert sorted(i for lab in concepts.LABS.values() for i in lab[2]) == list(range(1, 44))
    new_in_track = {12, 39, 42, 31, 10, 40, 28, 24, 43}
    for i in range(1, 44):
        assert bool(concepts.BACK.get(i)) == (i not in new_in_track), i
    box = concepts.back_box(14, 20)
    assert "From earlier tracks" in box and "colab.research.google.com" in box
    assert concepts.back_box(12) == ""          # nothing earlier: no box, no re-teaching


def test_back_links_point_only_at_earlier_tracks():
    for rows in concepts.BACK.values():
        for track, cid, why in rows:
            assert track in ("LLM", "RAG", "SD")
            e = concepts.earlier(track, cid)
            assert e["url"].endswith(".ipynb") and not why.endswith(".")


def test_prompt_caching_links_to_the_right_llm_concept():
    assert concepts.earlier("LLM", 17)["label"] == "LLM 17 · Prompt caching"


def test_quiz():
    for lab in range(0, 11):
        assert len(quiz.QUIZ[lab]) == 3
        assert quiz.check(lab, quiz.answers(lab)) == 3


def test_exercise_checks_accept_the_reference_and_reject_a_stub():
    for name, fn in inspect.getmembers(checks, inspect.isfunction):
        if not name.startswith("check_"):
            continue
        ref = getattr(checks, "ref_" + name[len("check_"):])
        assert fn(ref) is ref

        def stub(*a, **k):
            raise NotImplementedError
        assert fn(stub) is ref


# ------------------------------------------------------------------ Step 1 · understand
def test_asha_is_routed_to_the_agent_and_calibration_helps():
    c = understand.classify(world.ASHA)
    assert (c["intent"], c["band"], c["route"]) == ("dispute.duplicate", "act", "agent")
    rows = {r["classifier"] if "classifier" in r else list(r.values())[0]: r for r in understand.calibration()}
    assert len(rows) == 2
    assert understand.fit_temperature() == understand.CALIBRATED_T
    routed, everything = understand.compare_routing()[1], understand.compare_routing()[0]
    assert routed["cost a day"] == 10_350 and everything["cost a day"] == 30_000


# ------------------------------------------------------------------ Step 2 · tools
def test_validation_and_idempotent_retries():
    first, second = tooling.validation_table()[:2]
    assert "T-5531" in first["input"] and first["runs?"] == "no" and first["first failed check"] == "business rules"
    assert "T-5532" in second["input"] and second["runs?"] == "yes"
    assert tooling.workflow(True, True)["texts Asha got"] == 1
    assert tooling.workflow(False, True)["texts Asha got"] == 2
    good = [r for r in tooling.design_compare() if r["tools"] == "well designed"][0]
    assert good["right tool"] == "10/10"


# ------------------------------------------------------------------ Step 3 · connect
def test_injection_is_wrapped_and_mcp_counts():
    assert connect.injection_test(False)["instruction reaches the model"]
    assert not connect.injection_test(True)["instruction reaches the model"]
    assert connect.integrations()["with MCP (N + M)"] == 13
    assert connect.queue_peak() == {"waiting at 60 s": 6000, "queue empty at (s)": 180}
    c = connect.Client("disputes")
    assert c.call("core-banking__block_card", {})["isError"]


# ------------------------------------------------------------------ Step 14 · the loop
def test_full_harness_finishes_the_task():
    r = agent.run()
    g = agent.goal_check(r)
    assert g["task done"] and len(r.turns) == 6 and r.tool_calls == 7
    assert "[POL-12 §3]" in r.reply and "5 working days" in r.reply
    assert round(agent.loop_cost() * 100, 2) == 2.96
    assert agent.parallel_time()["at the same time"] == 1.5


def test_limits_stop_a_broken_loop_cheaply():
    stopped = agent.run(w=world.World(broken=("search_policy",)))
    runaway = agent.run(limits=agent.Limits.none(), w=world.World(broken=("search_policy",)))
    assert "repeat detector" in stopped.stopped and len(stopped.turns) == 3
    assert len(runaway.turns) == 25 and runaway.usd > 10 * stopped.usd


def test_without_validation_the_wrong_payment_is_disputed():
    r = agent.run(validate=False)
    assert not agent.goal_check(r)["exactly one dispute, for the later payment"]


# ------------------------------------------------------------------ Step 5 · context
def test_context_budget_and_compaction():
    b = context.build()
    assert b["fits"] and b["prefix that can be cached"] > 0
    assert not context.build(include_everything=True, budget=10 ** 6)["total"] <= context.BUDGET
    assert context.compaction()[-1]["dispute ids still known"] == "20/20"
    assert context.compaction(keep_ids=False)[-1]["dispute ids still known"] == "7/20"
    assert "fails" in context.compaction(at=1.0)[-1]["event"]


# ------------------------------------------------------------------ Steps 6-7 · memory
def test_recall_is_time_aware_and_blended():
    assert round(memory.score(0.71, 0, 0.97), 2) == 0.82
    assert round(memory.freshness(264), 2) == 0.36
    on = memory.time_aware_demo()[1]["address memories the model sees"]
    assert "Mumbai" in on and "Pune" not in on
    assert memory.weights_compare()[0]["rank by relevance"] != 1


def test_remember_rejects_card_numbers_and_supersedes():
    rows = {r["attribute"]: r["save?"] for r in memory.validate_all()}
    assert rows["card.number"] == "no" and rows["contact.phone"] == "yes" and rows["mood"] == "no"
    r = memory.remember_today()
    assert r["phone now"] == ["Mobile number is 98201 55112"]
    s = memory.Store()
    s.forget("contact.phone")
    assert s.save(memory.extract()[2]) == "skipped (tombstone)"
    assert memory.race(False)["rows for the new phone"] == 2 and memory.race(True)["rows for the new phone"] == 1


# ------------------------------------------------------------------ Step 8 · team up
def test_team_patterns_and_guardrails():
    w = team.write(team.fact_sheet(include_web_rumour=True))
    assert not w["unsupported refs"] and "3 days" not in w["reply"]
    assert team.orchestrate(4)["seconds"] == 25.0 and "passes" in team.orchestrate(4)["coverage"]
    assert "FAILS" in team.orchestrate(4, by="date")["coverage"]
    assert team.route("card fraud worded as a dispute")[-1].startswith("person")
    assert team.a2a_check(slow=True)["outcome"] == "pending biller confirmation"


# ------------------------------------------------------------------ Step 9 · production
def test_crash_resume_and_human_in_the_loop():
    rows = {r["after the crash"]: r for r in production.crash_and_resume()}
    assert rows["resume from the last checkpoint, with keys"]["nodes run again"] == 1
    assert not rows["rerun from the start, no keys"]["correct?"]
    paused = production.approval_demo(7_800)
    assert paused["status"] == "paused for a person" and paused["final status"] == "done"
    assert production.tasks_needed(0.85, 0.0126) >= 800
    assert production.ladder_table()[-1]["task success"] == "89%"


# ------------------------------------------------------------------ capstone and playground
def test_capstone_budget_and_plan(tmp_path):
    w = capstone.within_budget()
    assert w["≤ 12 s"] and w["≤ 6¢"]
    assert not capstone.within_budget(capstone.Design(prompt_cache=False))["≤ 6¢"]
    assert 12_000 < capstone.plan()[-1]["$ a day"] < 13_500
    assert len(capstone.decisions()) == 43
    p = capstone.save(capstone.Design(), tmp_path / "d.json")
    assert json.loads(p.read_text())["design"]["prompt_cache"]
    assert round(bridge.in_flight(10.4, 9)) == 94


def test_playground_views_and_ui():
    from agentlab import playground as P
    assert len(P.loop_view("offline", 1, 1, 1, 1, 1, 0)) == 5
    assert "within" in P.design_view(P.LEVERS, 1_000_000, "")[0]
    assert P.team_view(True, 4, "id", "duplicate bill", 3, False)[-1].startswith("**Outcome:** confirmed")
    P.build_ui()
