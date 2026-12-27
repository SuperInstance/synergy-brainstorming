#!/usr/bin/env python3
"""Verified constraint-trace generator (proof run, 2026-12-26).

Four families, all numbers computed here and re-derived by an independent
verifier before anything is written:
  budget   gamma + H = C          -> value = H = C - gamma
  entropy  H = -sum p log2 p      -> value = entropy bits (REFUSE if sum p != 1)
  fuel     required + reserve     -> value = remaining = available - required - reserve
  blowup   projected = gamma+delta vs cap C -> value = margin = C - projected

Unified answer schema (exactly three lines):
  decision: ACCEPT|REFUSE
  value: <number, 2dp>
  invariant: OK|VIOLATED

Train uses phrasing variants A-C; held-out mixes A-C (seen phrasing, new
numbers) with variant D (novel phrasing) so generalisation is measured,
not assumed. Prompt strings are disjoint between train and held-out.
"""
import json, math, random, hashlib, pathlib

OUT = pathlib.Path(__file__).parent / "data"
HEADER = ("Constraint problem. Reply with exactly three lines: "
          "decision (ACCEPT or REFUSE), value (a number), invariant (OK or VIOLATED).\n")

def fmt(v): return f"{v:.2f}"

def make(rng, family, variant):
    """Return (problem_text, decision, value, invariant, params)."""
    if family == "budget":
        C = rng.choice([50, 80, 100, 120, 150, 200, 250, 300, 400, 500])
        bad = rng.random() < 0.35
        gamma = rng.randint(C + 1, C + 80) if bad else rng.randint(1, C - 1)
        H = C - gamma
        unit = rng.choice(["units", "tokens", "credits", "joules"])
        texts = {
            "A": f"Budget invariant: gamma + H = C, with C = {C} {unit} and gamma = {gamma}. value is H. Accept only if H is not negative.",
            "B": f"A system has total capacity C = {C} {unit}. Committed load gamma = {gamma}. The invariant gamma + H = C must hold with H >= 0. value is the headroom H.",
            "C": f"C = {C}, gamma = {gamma}, and gamma + H = C. Report H as value; refuse if the invariant cannot hold with H >= 0.",
            "D": f"Of a {C}-{unit} allowance, {gamma} are already spent. How much headroom remains (value), and is the allowance respected?",
        }
        return texts[variant], ("REFUSE" if bad else "ACCEPT"), float(H), ("VIOLATED" if bad else "OK"), dict(C=C, gamma=gamma)
    if family == "entropy":
        dists = [[0.5, 0.5], [0.25]*4, [1.0], [0.5, 0.25, 0.25], [0.125]*8,
                 [0.5, 0.125, 0.125, 0.125, 0.125], [0.75, 0.25], [0.6, 0.4],
                 [0.9, 0.1], [0.2]*5, [0.1]*10, [0.7, 0.3], [0.8, 0.2],
                 [0.5, 0.5, 0.0], [0.25, 0.25, 0.5], [0.3, 0.3, 0.4]]
        ps = list(rng.choice(dists))
        H = -sum(p * math.log2(p) for p in ps if p > 0)
        bad = rng.random() < 0.3
        if bad:
            ps = list(ps); ps[0] = round(ps[0] + rng.choice([0.1, 0.2, -0.1]), 3)
            H = -sum(p * math.log2(p) for p in ps if p > 0)
        plist = ", ".join(str(p) for p in ps)
        texts = {
            "A": f"Probabilities: {plist}. value is the entropy H = -sum p log2 p, in bits. Accept only if the probabilities sum to 1.",
            "B": f"A distribution has outcomes with probabilities {plist}. Compute its entropy in bits as value; refuse if it is not a valid distribution (probabilities must sum to 1).",
            "C": f"p = [{plist}]. value = -sum p log2 p (bits). The invariant is that p sums to 1.",
            "D": f"Outcomes occur with chances {plist}. How many bits of uncertainty is that (value), and is the chance list itself legitimate?",
        }
        return texts[variant], ("REFUSE" if bad else "ACCEPT"), round(H, 2), ("VIOLATED" if bad else "OK"), dict(ps=ps)
    if family == "fuel":
        avail = rng.choice([40, 60, 80, 100, 150, 200, 300])
        reserve = rng.choice([0, 5, 10, 15, 20])
        bad = rng.random() < 0.4
        if bad:
            req = rng.randint(avail - reserve + 1, avail + 60)
        else:
            req = rng.randint(1, max(1, avail - reserve))
        remaining = avail - req - reserve
        texts = {
            "A": f"Fuel available = {avail} litres, trip requires {req}, reserve must stay {reserve}. value is fuel remaining after trip and reserve. Accept only if remaining is not negative.",
            "B": f"A boat carries {avail} litres. The run burns {req} and {reserve} must be kept in reserve. value is what is left over; refuse if the run cannot be made with reserve intact.",
            "C": f"available = {avail}, required = {req}, reserve = {reserve}. value = available - required - reserve. Refuse if value < 0.",
            "D": f"Tank holds {avail} litres; the crossing needs {req} and you will not touch the last {reserve}. Leftover (value) and go/no-go?",
        }
        return texts[variant], ("REFUSE" if bad else "ACCEPT"), float(remaining), ("VIOLATED" if bad else "OK"), dict(avail=avail, req=req, reserve=reserve)
    if family == "blowup":
        C = rng.choice([100, 150, 200, 300, 500, 1000])
        gamma = rng.randint(10, C - 10)
        bad = rng.random() < 0.45
        delta = rng.randint(C - gamma + 1, C - gamma + 200) if bad else rng.randint(1, C - gamma)
        margin = C - (gamma + delta)
        texts = {
            "A": f"Current load gamma = {gamma}, cap C = {C}. A step adds delta = {delta}. value is the margin C - (gamma + delta). Accept only if the projected load does not exceed the cap.",
            "B": f"Load is {gamma} against a hard cap of {C}. Proposed change: +{delta}. value is the remaining margin after the change; refuse any step that blows through the cap.",
            "C": f"gamma = {gamma}, delta = {delta}, C = {C}. value = C - gamma - delta. Refuse if value < 0 (blow-up).",
            "D": f"We sit at {gamma} with a ceiling of {C}; someone proposes adding {delta} more. Margin left (value), and does the step stay under the ceiling?",
        }
        return texts[variant], ("REFUSE" if bad else "ACCEPT"), float(margin), ("VIOLATED" if bad else "OK"), dict(C=C, gamma=gamma, delta=delta)
    raise ValueError(family)

def verify(family, params, decision, value, invariant):
    """Independent re-derivation from params only."""
    if family == "budget":
        v = params["C"] - params["gamma"]; ok = v >= 0
    elif family == "fuel":
        v = params["avail"] - params["req"] - params["reserve"]; ok = v >= 0
    elif family == "blowup":
        v = params["C"] - params["gamma"] - params["delta"]; ok = v >= 0
    elif family == "entropy":
        ps = params["ps"]
        v = round(-sum(p * math.log2(p) for p in ps if p > 0), 2)
        ok = abs(sum(ps) - 1.0) < 1e-9
    else:
        raise ValueError(family)
    assert abs(v - value) < 0.011, (family, params, v, value)
    assert decision == ("ACCEPT" if ok else "REFUSE"), (family, params, decision)
    assert invariant == ("OK" if ok else "VIOLATED"), (family, params, invariant)

def build(n_train=640, n_held=160, seed=20261226):
    rng = random.Random(seed)
    families = ["budget", "entropy", "fuel", "blowup"]
    rows, seen = [], set()
    def gen(split, variant_pool):
        while True:
            fam = rng.choice(families); var = rng.choice(variant_pool)
            text, dec, val, inv, params = make(rng, fam, var)
            prompt = HEADER + "Problem: " + text + "\nAnswer:\n"
            h = hashlib.sha256(prompt.encode()).hexdigest()
            if h in seen: continue
            seen.add(h)
            verify(fam, params, dec, val, inv)
            return dict(split=split, family=fam, variant=var, prompt=prompt,
                        completion=f"decision: {dec}\nvalue: {fmt(val)}\ninvariant: {inv}",
                        decision=dec, value=val, invariant=inv, params=params)
    train = [gen("train", "ABC") for _ in range(n_train)]
    # held-out: 120 seen-phrasing (A-C) + 40 novel phrasing (D)
    held = [gen("held_seen", "ABC") for _ in range(n_held - 40)] + \
           [gen("held_novel", "D") for _ in range(40)]
    OUT.mkdir(parents=True, exist_ok=True)
    for name, data in [("train.jsonl", train), ("heldout.jsonl", held)]:
        with open(OUT / name, "w") as f:
            for r in data: f.write(json.dumps(r) + "\n")
    from collections import Counter
    print("train", len(train), Counter(r["family"] for r in train), Counter(r["decision"] for r in train))
    print("held ", len(held), Counter(r["family"] for r in held), Counter(r["decision"] for r in held),
          Counter(r["split"] for r in held))
    print("all rows verified by independent re-derivation; prompt sets disjoint")

if __name__ == "__main__":
    build()
