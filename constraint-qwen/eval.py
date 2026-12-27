#!/usr/bin/env python3
"""Eval base (or base+LoRA adapter) on held-out constraint problems.
Greedy decode, parse the 3-field schema, score:
  format_ok, decision_acc, value_exact (|err|<=0.011), invariant_acc,
  all_correct, refusal correctness on REFUSE-required subset,
  false-accept rate. Breakdown by family and by split (seen/novel phrasing).
"""
import argparse, json, re, time, pathlib
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

BASE = "/home/caseydigennaro/models/Qwen3-0.6B-BF16"
HERE = pathlib.Path(__file__).parent

def parse(text):
    d = re.search(r"decision:\s*(ACCEPT|REFUSE)", text, re.I)
    v = re.search(r"value:\s*(-?\d+(?:\.\d+)?)", text, re.I)
    i = re.search(r"invariant:\s*(OK|VIOLATED)", text, re.I)
    if not (d and v and i):
        return None
    return d.group(1).upper(), float(v.group(1)), i.group(1).upper()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--batch", type=int, default=20)
    args = ap.parse_args()

    rows = [json.loads(l) for l in open(HERE / "data/heldout.jsonl")]
    tok = AutoTokenizer.from_pretrained(BASE)
    tok.padding_side = "left"
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.bfloat16).cuda().eval()
    if args.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter).eval()

    outs, t0 = [], time.time()
    with torch.no_grad():
        for s in range(0, len(rows), args.batch):
            chunk = rows[s:s + args.batch]
            enc = tok([r["prompt"] for r in chunk], return_tensors="pt",
                      padding=True).to("cuda")
            gen = model.generate(**enc, max_new_tokens=40, do_sample=False,
                                 pad_token_id=tok.pad_token_id)
            for j, r in enumerate(chunk):
                text = tok.decode(gen[j][enc["input_ids"].shape[1]:],
                                  skip_special_tokens=True)
                outs.append(text)
            print(f"{min(s+args.batch,len(rows))}/{len(rows)} {time.time()-t0:.0f}s", flush=True)
    wall = time.time() - t0

    scored = []
    for r, text in zip(rows, outs):
        p = parse(text)
        scored.append(dict(family=r["family"], split=r["split"],
                           gold_decision=r["decision"], gold_value=r["value"],
                           gold_invariant=r["invariant"], raw=text[:300],
                           parsed=p, format_ok=p is not None,
                           decision_ok=bool(p and p[0] == r["decision"]),
                           value_ok=bool(p and abs(p[1] - r["value"]) <= 0.011),
                           invariant_ok=bool(p and p[2] == r["invariant"])))
        scored[-1]["all_ok"] = all(scored[-1][k] for k in
                                   ("format_ok", "decision_ok", "value_ok", "invariant_ok"))

    def agg(sub):
        n = len(sub)
        if n == 0: return {}
        ref = [x for x in sub if x["gold_decision"] == "REFUSE"]
        return dict(n=n,
                    format_ok=round(sum(x["format_ok"] for x in sub) / n, 4),
                    decision_acc=round(sum(x["decision_ok"] for x in sub) / n, 4),
                    value_exact=round(sum(x["value_ok"] for x in sub) / n, 4),
                    invariant_acc=round(sum(x["invariant_ok"] for x in sub) / n, 4),
                    all_correct=round(sum(x["all_ok"] for x in sub) / n, 4),
                    refusal_n=len(ref),
                    refusal_correct=round(sum(x["decision_ok"] for x in ref) / len(ref), 4) if ref else None,
                    false_accepts=sum(1 for x in ref if x["parsed"] and x["parsed"][0] == "ACCEPT"))
    summary = dict(tag=args.tag, adapter=args.adapter, base=BASE, n=len(rows),
                   wall_s=round(wall, 1), overall=agg(scored),
                   by_family={f: agg([x for x in scored if x["family"] == f])
                              for f in sorted({x["family"] for x in scored})},
                   by_split={s: agg([x for x in scored if x["split"] == s])
                             for s in sorted({x["split"] for x in scored})})
    (HERE / "results").mkdir(exist_ok=True)
    json.dump(dict(summary=summary, rows=scored),
              open(HERE / f"results/eval_{args.tag}.json", "w"), indent=1, default=str)
    print(json.dumps(summary, indent=1))

if __name__ == "__main__":
    main()
