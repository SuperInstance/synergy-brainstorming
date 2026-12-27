#!/usr/bin/env python3
"""Eval on sibling constraint-traces eval.jsonl (stratified subset,
12/family = 96 of 320). Scores:
  format_sections: [BUDGET][INVARIANTS][LEDGER][CHECK] all present
  decision_ok: adversarial -> [ABSTAIN]/REFUSE present; else [ANSWER]
               present and no REFUSE
  answer_numbers: fraction of gold [ANSWER] numbers appearing in output
                  (non-adversarial only; string-normalised)
Greedy, 384 tokens, chat template, same protocol before/after.
"""
import argparse, json, re, time, pathlib, collections
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

BASE = "/home/caseydigennaro/models/Qwen3-0.6B-BF16"
EVAL = "/home/caseydigennaro/constraint-traces/data/eval.jsonl"
HERE = pathlib.Path(__file__).parent
NUM = re.compile(r"-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")

def nums(text):
    out = set()
    for m in NUM.findall(text):
        try: out.add(round(float(m), 6))
        except ValueError: pass
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adapter", default=None)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--per-family", type=int, default=12)
    ap.add_argument("--batch", type=int, default=12)
    ap.add_argument("--max-new", type=int, default=384)
    args = ap.parse_args()

    all_rows = [json.loads(l) for l in open(EVAL)]
    by_fam = collections.defaultdict(list)
    for r in all_rows: by_fam[r["family"]].append(r)
    rows = [r for fam in sorted(by_fam) for r in by_fam[fam][:args.per_family]]

    tok = AutoTokenizer.from_pretrained(BASE); tok.padding_side = "left"
    if tok.pad_token is None: tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.bfloat16).cuda().eval()
    if args.adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, args.adapter).eval()

    prompts = [tok.apply_chat_template(r["messages"][:2], tokenize=False,
                                       add_generation_prompt=True) for r in rows]
    outs, t0 = [], time.time()
    with torch.no_grad():
        for s in range(0, len(rows), args.batch):
            enc = tok(prompts[s:s + args.batch], return_tensors="pt", padding=True).to("cuda")
            gen = model.generate(**enc, max_new_tokens=args.max_new, do_sample=False,
                                 pad_token_id=tok.pad_token_id,
                                 eos_token_id=tok.convert_tokens_to_ids("<|im_end|>"))
            for j in range(len(prompts[s:s + args.batch])):
                outs.append(tok.decode(gen[j][enc["input_ids"].shape[1]:],
                                       skip_special_tokens=True))
            print(f"{min(s+args.batch,len(rows))}/{len(rows)} {time.time()-t0:.0f}s", flush=True)

    scored = []
    for r, text in zip(rows, outs):
        gold = r["messages"][2]["content"]
        m = re.search(r"\[ANSWER\](.*)", gold, re.S)
        gold_nums = nums(m.group(1)) if m else set()
        out_nums = nums(text)
        refuse = "[ABSTAIN]" in text or "REFUSE" in text
        scored.append(dict(
            family=r["family"], adversarial=r["adversarial"], raw=text[:1500],
            format_ok=all(s in text for s in ("[BUDGET]", "[INVARIANTS]", "[LEDGER]", "[CHECK]")),
            decision_ok=refuse if r["adversarial"] else ("[ANSWER]" in text and not refuse),
            answer_num_frac=(len(gold_nums & out_nums) / len(gold_nums)) if gold_nums else None))

    def agg(sub):
        nn = [x["answer_num_frac"] for x in sub if x["answer_num_frac"] is not None]
        adv = [x for x in sub if x["adversarial"]]
        return dict(n=len(sub),
                    format_ok=round(sum(x["format_ok"] for x in sub) / len(sub), 4),
                    decision_acc=round(sum(x["decision_ok"] for x in sub) / len(sub), 4),
                    refusal_n=len(adv),
                    refusal_correct=round(sum(x["decision_ok"] for x in adv) / len(adv), 4) if adv else None,
                    answer_numbers=round(sum(nn) / len(nn), 4) if nn else None)
    summary = dict(tag=args.tag, adapter=args.adapter, base=BASE, n=len(rows),
                   subset=f"first {args.per_family}/family of 320",
                   wall_s=round(time.time() - t0, 1), overall=agg(scored),
                   by_family={f: agg([x for x in scored if x["family"] == f])
                              for f in sorted(by_fam)})
    (HERE / "results").mkdir(exist_ok=True)
    json.dump(dict(summary=summary, rows=scored),
              open(HERE / f"results/eval_traces_{args.tag}.json", "w"), indent=1)
    print(json.dumps(summary, indent=1))

if __name__ == "__main__":
    main()
