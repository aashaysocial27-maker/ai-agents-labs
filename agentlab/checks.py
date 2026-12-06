"""Checks for the ✏️ exercises. Each prints ✅ or ❌ with a hint and returns the function to use next: yours if it
passed, else the reference one, so "Run all" always works and later cells still teach."""
from __future__ import annotations

import math


def _ok(msg):
    print("✅", msg)


def _fail(msg, hint):
    print("❌", msg)
    print("   Hint:", hint)
    print("   Using the reference version so the rest of the notebook runs.")


def _safe(fn, *a):
    try:
        return fn(*a), None
    except NotImplementedError:
        return None, "not written yet (it raises NotImplementedError)"
    except Exception as e:  # show learners their error without stopping the notebook
        return None, f"{type(e).__name__}: {e}"


def _run(fn, ref, cases, name, hint, close=None):
    for args in cases:
        got, err = _safe(fn, *args)
        want = ref(*args)
        same = (abs(got - want) <= close if close is not None and isinstance(got, (int, float)) and got is not None
                else got == want)
        if err or not same:
            _fail(f"{name}{args if len(str(args)) < 120 else ''}: " + (err or f"got {got!r}, expected {want!r}"), hint)
            return ref
    _ok(f"{name} works on {len(cases)} cases.")
    return fn


# ------------------------------------------------------------------ Lab 0 · Little's law
def ref_in_flight(per_second: float, seconds: float) -> float:
    return per_second * seconds


def check_in_flight(fn):
    return _run(fn, ref_in_flight, [(10.4, 9), (35, 2.6), (3.5, 9), (0, 9)], "in_flight",
                "runs in flight = tasks arriving per second × seconds each task takes (Little's law).", close=1e-6)


# ------------------------------------------------------------------ Lab 1 · cost of a route mix
def ref_mix_cost(shares: dict, cents: dict, per_day: int) -> float:
    return round(sum(shares[k] * cents[k] for k in shares) * per_day / 100, 2)


def check_mix_cost(fn):
    s = {"code": 0.35, "one call": 0.25, "agent": 0.30, "ask": 0.10}
    c = {"code": 0.0, "one call": 0.5, "agent": 3.0, "ask": 0.1}
    cases = [(s, c, 1_000_000), ({"agent": 1.0}, {"agent": 3.0}, 1_000_000), (s, c, 3_000_000),
             ({"code": 0.5, "agent": 0.5}, {"code": 0.0, "agent": 4.0}, 10_000)]
    return _run(fn, ref_mix_cost, cases, "mix_cost",
                "for each path: share × cents per message; add them up; × messages a day; ÷ 100 for dollars; "
                "round to 2 places.", close=0.01)


# ------------------------------------------------------------------ Lab 2 · idempotency keys
def ref_dispute_key(customer_id: str, transaction_id: str) -> str:
    return f"{customer_id}:{transaction_id}"


def check_dispute_key(fn):
    cases = [("CUST-2231", "T-5532"), ("CUST-2231", "T-5531"), ("CUST-0007", "T-1")]
    w = _run(fn, ref_dispute_key, cases, "dispute_key",
             "the same dispute must always get the same key: '<customer_id>:<transaction_id>', nothing random, "
             "no time.")
    a, b = w("CUST-2231", "T-5532"), w("CUST-2231", "T-5532")
    if a != b:
        print("❌ two calls for the same dispute gave different keys: a retry would open a second dispute.")
    return w


# ------------------------------------------------------------------ Lab 3 · N × M vs N + M
def ref_integrations(apps: int, systems: int, with_mcp: bool) -> int:
    return apps + systems if with_mcp else apps * systems


def check_integrations(fn):
    cases = [(5, 8, False), (5, 8, True), (1, 8, False), (1, 8, True), (12, 30, False), (12, 30, True)]
    return _run(fn, ref_integrations, cases, "integrations",
                "without MCP each app connects to each system (apps × systems); with MCP each app writes one "
                "client and each system one server (apps + systems).")


# ------------------------------------------------------------------ Lab 4 · loop cost
def ref_loop_cost(input_tokens: int, cached_share: float, output_tokens: int) -> float:
    fresh = input_tokens * (1 - cached_share)
    return round((fresh * 3.0 + input_tokens * cached_share * 0.3 + output_tokens * 15.0) / 1e6 * 100, 3)


def check_loop_cost(fn):
    cases = [(21_000, 0.8, 800), (21_000, 0.0, 800), (8_000, 0.5, 300), (0, 0.8, 0)]
    return _run(fn, ref_loop_cost, cases, "loop_cost",
                "fresh input at $3/M, cached input at $0.30/M, output at $15/M; the answer is in cents (× 100), "
                "rounded to 3 places.", close=0.001)


# ------------------------------------------------------------------ Lab 5 · fit the budget
def ref_fit(parts: list, budget: int) -> list:
    kept = sorted(parts, key=lambda p: p[2])
    while sum(p[1] for p in kept) > budget:
        kept.pop()
    return [p[0] for p in kept]


def check_fit(fn):
    parts = [("instructions", 170, 0), ("tools", 680, 0), ("task", 22, 0), ("skill", 150, 1), ("memories", 40, 2),
             ("steps so far", 380, 3), ("evidence", 130, 4), ("all policies", 8000, 9)]
    cases = [(parts, 8000), (parts, 1200), (parts, 900), (parts, 20_000)]
    return _run(fn, ref_fit, cases, "fit",
                "sort by priority (lowest number first), then drop from the end until the total fits; return the "
                "names in priority order.")


# ------------------------------------------------------------------ Lab 6 · retrieval score
def ref_memory_score(relevance: float, age_days: float, importance: float, half_life: float = 180) -> float:
    return round(0.6 * relevance + 0.2 * 0.5 ** (age_days / half_life) + 0.2 * importance, 3)


def check_memory_score(fn):
    cases = [(0.71, 0, 0.97), (0.62, 396, 0.9), (0.74, 1100, 0.1), (1.0, 180, 1.0), (0.0, 360, 0.0)]
    return _run(fn, ref_memory_score, cases, "memory_score",
                "0.6 × relevance + 0.2 × freshness + 0.2 × importance, where freshness = 0.5 ** (age / 180); "
                "round to 3 places.", close=0.001)


# ------------------------------------------------------------------ Lab 7 · M/M/c utilisation
def ref_utilisation(jobs_per_second: float, seconds_each: float, workers: int) -> float:
    return round(jobs_per_second * seconds_each / workers, 3)


def check_utilisation(fn):
    cases = [(12, 1.5, 24), (12, 1.5, 18), (12, 1.5, 30), (36, 1.5, 24), (0, 1.5, 24)]
    return _run(fn, ref_utilisation, cases, "utilisation",
                "busy workers = jobs per second × seconds each (Little's law); utilisation = busy ÷ workers.",
                close=0.001)


# ------------------------------------------------------------------ Lab 8 · coverage
def ref_coverage_ok(chunks: list, ids: list) -> bool:
    flat = [i for c in chunks for i in c]
    return sorted(flat) == sorted(ids)


def check_coverage_ok(fn):
    ids = [f"S-{i:02d}" for i in range(1, 41)]
    by_id = [ids[i::4] for i in range(4)]
    by_range = [ids[0:10], ids[9:20], ids[19:30], ids[29:40]]
    gap = [ids[0:10], ids[10:20], ids[20:30], ids[30:39]]
    cases = [(by_id, ids), (by_range, ids), (gap, ids), ([ids], ids)]
    return _run(fn, ref_coverage_ok, cases, "coverage_ok",
                "every id exactly once: no id missing and none checked twice. Compare the sorted lists.")


# ------------------------------------------------------------------ Lab 9 · how many eval tasks
def ref_standard_error(p: float, n: int) -> float:
    return round(math.sqrt(p * (1 - p) / n) * 100, 2)


def check_standard_error(fn):
    cases = [(0.85, 200), (0.85, 800), (0.71, 200), (0.5, 100), (0.99, 1000)]
    return _run(fn, ref_standard_error, cases, "standard_error",
                "√(p × (1 − p) ÷ n), in percentage points (× 100), rounded to 2 places.", close=0.01)


# ------------------------------------------------------------------ Lab 10 · capstone: task budget
def ref_task_ok(stage_seconds: list, stage_cents: list, max_s: float = 12.0, max_cents: float = 6.0) -> bool:
    return sum(stage_seconds) <= max_s and sum(stage_cents) <= max_cents


def check_task_ok(fn):
    cases = [([0.055, 2.4, 1.5, 1.6, 0.7, 2.0, 0.8], [0, 2.96, 0.5, 0.05, 0, 0.1, 0.45]),
             ([0.055, 2.4, 2.5, 1.6, 0.7, 2.0, 0.8], [0, 7.5, 0.5, 0.05, 0, 0.1, 0.45]),
             ([0.055, 2.4, 1.5, 11.6, 0.7, 2.0, 0.8], [0, 2.96, 0.5, 0.05, 0, 0.1, 0.45]),
             ([1.0] * 12, [0.5] * 12)]
    return _run(fn, ref_task_ok, cases, "task_ok",
                "add up the seconds and the cents across stages; both totals must be within the budget "
                "(≤ 12 s and ≤ 6¢).")
