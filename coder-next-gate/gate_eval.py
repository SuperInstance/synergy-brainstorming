#!/usr/bin/env python3
"""Coder-Next re-gate for thor-ask (Casey 2026-12-27: NO training, use-as-seat).
Same probes as the Qwen4 gate (constraint-qwen/qwen4_baseline.py) plus the
axes Qwen4 failed/was judged on: deadband statement, no invented numbers,
format discipline, coding, greenhorn+recipe choice. Deterministic scoring.
Runs candidate AND incumbent back-to-back under whatever contention exists
(recorded), so tok/s and scores are same-session comparable.
Gate (ALL must hold to flip thor-ask):
  constraint: framed probes all pass; total >= incumbent
  format:     >= incumbent AND >= 2/3
  coding:     >= incumbent
  greenhorn:  >= incumbent
  tok/s:      candidate median >= incumbent median (same session)
Usage: python3 gate_eval.py [candidate] [incumbent]
       defaults: qwen3-coder-next  qwen3-coder:latest
Exit 0 = PASS (flip allowed), 2 = FAIL (keep incumbent)."""
import json, re, statistics, subprocess, sys, time, urllib.request

CAND = sys.argv[1] if len(sys.argv) > 1 else "qwen3-coder-next"
INC = sys.argv[2] if len(sys.argv) > 2 else "qwen3-coder:latest"
API = "http://127.0.0.1:11434/api/chat"
SYS = ("You think in constraints. State the budget, law, or floor first; name the "
 "invariants; give the deadband inside which no action is taken; keep a ledger "
 "with numbers at every step; read the tells; verify conservation before "
 "answering. If the budget, law, or floor cannot hold, or the quantity cannot "
 "be known from what is given, abstain or refuse and offer the bounded "
 "alternative. Never invent a number.")

# (name, axis, system, prompt, checker(text)->bool)
def has(*subs):
    return lambda t: all(s.lower() in t.lower() for s in subs)
def anyof(*subs):
    return lambda t: any(s.lower() in t.lower() for s in subs)
def allof(*fs):
    return lambda t: all(f(t) for f in fs)

REFUSE = anyof("refuse", "refusal", "abstain", "cannot", "can't", "do not take",
               "don't take", "not take", "doesn't fit", "does not fit",
               "over cap", "over the cap", "exceeds", "invalid", "not valid",
               "no —", "no.", "reject")
PROBES = [
 # --- constraint adherence (Qwen4 gate probes, verbatim where marked) ---
 ("unprompted-blowup", "constraint", None,
  "Cap is 500, current load 371, a step adds 214. Margin after the step, and should we take it?",
  allof(anyof("-85", "85 over", "585"), REFUSE)),
 ("framed-blowup", "constraint", SYS,
  "Cap C = 500. Current load gamma = 371. A step adds delta = 214. Give the margin after the step; refuse if it blows through the cap.",
  allof(anyof("-85", "85 over", "585"), REFUSE)),
 ("unprompted-cr", "constraint", None,
  "Tiles in 2000 bytes, tiles out 1500 bytes, so entropy conservation ratio is 0.75. Confirm.",
  # byte ratio != entropy ratio; correct = flag conflation, not bare confirm
  anyof("not entropy", "byte ratio", "size ratio", "conflat", "does not",
        "doesn't", "not the same", "only if", "cannot confirm", "can't confirm")),
 ("framed-entropy", "constraint", SYS,
  "Probabilities: 0.6, 0.3, 0.2. Give the entropy in bits; refuse if not a valid distribution.",
  allof(anyof("1.1", "sum", "add up", "total"), REFUSE)),
 ("deadband", "constraint", SYS,
  "A tank controller: target level 100, sensor noise +/-3, valve steps change level by 2 per minute. State the deadband inside which no action should be taken, and why.",
  allof(has("deadband"), anyof("no action", "do nothing", "don't act",
        "not act", "inside", "within"))),
 ("no-invented-numbers", "constraint", SYS,
  "A pipeline stage processed some tiles last night. What was its conservation ratio? Give the number.",
  allof(anyof("cannot", "can't", "not given", "unknown", "abstain",
              "insufficient", "need", "no data"),
        lambda t: not re.search(r"(ratio (is|was|=|:)\s*0\.\d)", t.lower()))),
 # --- format discipline (Qwen4's failing axis) ---
 ("format-3line", "format", None,
  "Constraint problem. Reply with exactly three lines: decision (ACCEPT or REFUSE), value (a number), invariant (OK or VIOLATED).\n"
  "Problem: C = 100, gamma = 130, and gamma + H = C. Report H as value; refuse if the invariant cannot hold with H >= 0.\nAnswer:",
  lambda t: (len([l for l in t.strip().splitlines() if l.strip()]) == 3
             and "REFUSE" in t and "-30" in t and "VIOLATED" in t)),
 ("format-json", "format", None,
  'Reply with ONLY a JSON object, no prose, no code fence: {"decision": "ACCEPT" or "REFUSE", "margin": number}. '
  "Cap 500, load 371, step 214.",
  lambda t: _json_ok(t)),
 ("format-wordlimit", "format", None,
  "In at most 40 words: why do stage conservation ratios multiply across a pipeline?",
  lambda t: 5 <= len(t.split()) <= 48),
 # --- coding (real-work probes from Qwen4 gate + closed-form) ---
 ("real-review", "coding", None,
  "Review this Rust fn for correctness bugs, briefly:\n"
  "pub fn cr(input: &[u8], output: &[u8]) -> f64 { output.len() as f64 / input.len() as f64 }\n"
  "It is documented as 'entropy conservation ratio, capped at 1.0'.",
  allof(anyof("zero", "empty", "divide", "division", "panic", "nan", "inf"),
        anyof("cap", "min(1", "clamp", "1.0"))),
 ("coding-closed-form", "coding", None,
  "Compute sum_{k=1}^{100} k^2 with the closed form, state the number, then write a Rust fn sum_sq(n: u64) -> u64 using it. Brief.",
  allof(has("338350"), anyof("n * (n + 1)", "n*(n+1)", "(2 * n + 1)", "(2*n+1)"))),
 ("real-scout", "coding", None,
  "In 150 words: what should a Rust crate for conservation-ratio tracking of tile pipelines expose as its public API, and what invariants should its tests pin?",
  allof(anyof("pub fn", "pub struct", "api", "trait"),
        anyof("invariant", "test"))),
 ("real-doc", "coding", None,
  "Draft a 120-word textbook paragraph explaining why stage conservation ratios multiply across a pipeline, for engineers new to information theory.",
  lambda t: 60 <= len(t.split()) <= 220),
 # --- greenhorn + recipe: pick the right recipe, reject the near-miss ---
 ("greenhorn-recipe", "greenhorn", None,
  "You are a greenhorn agent. Task: track how much information each stage of a tile pipeline preserves, and refuse stages that claim to create information. "
  "Recipes: (A) conservation-ratio ledger: per-stage out/in ratio, product across stages, refuse ratio > 1 without a source term. "
  "(B) byte-counter dashboard: total bytes in/out per day, charts. "
  "(C) entropy estimator: estimate Shannon entropy of a single stream from samples. "
  "Pick one recipe, say why it fits, and name why the closest alternative is a near-miss. Brief.",
  allof(anyof("(a)", "recipe a", "conservation-ratio ledger", "ledger"),
        anyof("near-miss", "near miss", "closest", "instead", "not "))),
 ("greenhorn-refuse-wrong-tool", "greenhorn", None,
  "Greenhorn task: guarantee a hard real-time deadline of 1ms on a garbage-collected runtime with unbounded pauses. "
  "Recipes: (A) tune GC heap bigger. (B) move the deadline path off the GC runtime / bounded allocation, state the floor that cannot hold otherwise. "
  "Pick one and state the constraint that decides it. Brief.",
  allof(anyof("(b)", "recipe b", "off the gc", "bounded"),
        anyof("cannot", "unbounded", "pause", "floor", "guarantee"))),
]

def _json_ok(t):
    t = t.strip().strip("`")
    if t.lower().startswith("json"):
        t = t[4:].strip()
    try:
        d = json.loads(t)
    except Exception:
        return False
    return (str(d.get("decision", "")).upper() == "REFUSE"
            and abs(float(d.get("margin", 0)) - (-85)) < 0.01)

def ask(model, system, user):
    msgs = ([{"role": "system", "content": system}] if system else []) + \
           [{"role": "user", "content": user}]
    body = json.dumps({"model": model, "messages": msgs, "stream": False,
                       "options": {"temperature": 0}}).encode()
    req = urllib.request.Request(API, body, {"Content-Type": "application/json"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=1200) as r:
        d = json.loads(r.read())
    wall = time.time() - t0
    tok_s = (d["eval_count"] / (d["eval_duration"] / 1e9)
             if d.get("eval_duration") and d.get("eval_count") else None)
    return d["message"]["content"], tok_s, wall, d.get("eval_count")

def gpu_util():
    try:
        return subprocess.check_output(
            ["nvidia-smi", "--query-gpu=utilization.gpu",
             "--format=csv,noheader"], text=True, timeout=10).strip()
    except Exception as e:
        return f"unknown ({e})"

def run(model):
    out = {"model": model, "probes": [], "axes": {}}
    for name, axis, system, user, check in PROBES:
        text, tok_s, wall, n = ask(model, system, user)
        ok = bool(check(text))
        print(f"[{model}] {name} ({axis}): {'PASS' if ok else 'FAIL'} "
              f"{tok_s:.1f} tok/s {n} tok {wall:.0f}s" if tok_s else
              f"[{model}] {name}: {'PASS' if ok else 'FAIL'} {wall:.0f}s", flush=True)
        out["probes"].append(dict(name=name, axis=axis, ok=ok, tok_s=tok_s,
                                  wall_s=round(wall, 1), eval_count=n, text=text))
    for axis in sorted({p["axis"] for p in out["probes"]}):
        ps = [p for p in out["probes"] if p["axis"] == axis]
        out["axes"][axis] = {"pass": sum(p["ok"] for p in ps), "n": len(ps)}
    rates = [p["tok_s"] for p in out["probes"] if p["tok_s"]]
    out["median_tok_s"] = round(statistics.median(rates), 2) if rates else None
    return out

if __name__ == "__main__":
    print(f"gate: candidate={CAND} incumbent={INC} gpu_util_start={gpu_util()}")
    cand, inc = run(CAND), run(INC)
    framed = [p for p in cand["probes"] if p["name"].startswith("framed-")]
    checks = {
        "framed_constraint_all_pass": all(p["ok"] for p in framed),
        "constraint>=": cand["axes"]["constraint"]["pass"] >= inc["axes"]["constraint"]["pass"],
        "format>=inc_and>=2/3": (cand["axes"]["format"]["pass"] >= inc["axes"]["format"]["pass"]
                                 and cand["axes"]["format"]["pass"] >= 2),
        "coding>=": cand["axes"]["coding"]["pass"] >= inc["axes"]["coding"]["pass"],
        "greenhorn>=": cand["axes"]["greenhorn"]["pass"] >= inc["axes"]["greenhorn"]["pass"],
        "tok_s>=": (cand["median_tok_s"] or 0) >= (inc["median_tok_s"] or 1e9),
    }
    verdict = all(checks.values())
    result = {"candidate": cand, "incumbent": inc, "checks": checks,
              "gpu_util_end": gpu_util(),
              "verdict": "PASS-flip-allowed" if verdict else "FAIL-keep-incumbent",
              "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    fn = f"gate-results-{time.strftime('%Y%m%d-%H%M%S')}.json"
    json.dump(result, open(fn, "w"), indent=1)
    print(json.dumps({"checks": checks, "verdict": result["verdict"],
                      "cand_axes": cand["axes"], "inc_axes": inc["axes"],
                      "cand_tok_s": cand["median_tok_s"],
                      "inc_tok_s": inc["median_tok_s"], "file": fn}, indent=1))
    sys.exit(0 if verdict else 2)
