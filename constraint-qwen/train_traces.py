#!/usr/bin/env python3
"""LoRA SFT v2 on sibling ~/constraint-traces (2,400 verified traces,
8 families, chat format). Same LoRA recipe as v1; completion-only loss
on the assistant trace. Shares GPU at low priority."""
import json, math, pathlib, time, random
import torch
from torch.utils.data import DataLoader, Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer, get_cosine_schedule_with_warmup
from peft import LoraConfig, get_peft_model

BASE = "/home/caseydigennaro/models/Qwen3-0.6B-BF16"
TRACES = "/home/caseydigennaro/constraint-traces/data/train.jsonl"
HERE = pathlib.Path(__file__).parent
CFG = dict(r=16, alpha=32, dropout=0.05, lr=2e-4, epochs=1, batch=4,
           grad_accum=4, max_len=1024, seed=20261226,
           targets=["q_proj", "k_proj", "v_proj", "o_proj",
                    "gate_proj", "up_proj", "down_proj"])

class DS(Dataset):
    def __init__(self, rows, tok):
        self.items, skipped = [], 0
        for r in rows:
            prompt = tok.apply_chat_template(r["messages"][:2], tokenize=False,
                                             add_generation_prompt=True)
            p = tok(prompt, add_special_tokens=False)["input_ids"]
            c = tok(r["messages"][2]["content"], add_special_tokens=False)["input_ids"] \
                + [tok.convert_tokens_to_ids("<|im_end|>")]
            if len(p) + len(c) > CFG["max_len"]:
                skipped += 1; continue
            self.items.append((p + c, [-100] * len(p) + c))
        print(f"dataset {len(self.items)} skipped_overlong {skipped}", flush=True)
    def __len__(self): return len(self.items)
    def __getitem__(self, i): return self.items[i]

def collate(batch, pad_id):
    m = max(len(x[0]) for x in batch)
    ii, ll, aa = [], [], []
    for ids, lab in batch:
        pad = m - len(ids)
        ii.append(ids + [pad_id] * pad); ll.append(lab + [-100] * pad)
        aa.append([1] * len(ids) + [0] * pad)
    return torch.tensor(ii), torch.tensor(ll), torch.tensor(aa)

def main():
    torch.manual_seed(CFG["seed"]); random.seed(CFG["seed"])
    tok = AutoTokenizer.from_pretrained(BASE)
    if tok.pad_token is None: tok.pad_token = tok.eos_token
    rows = [json.loads(l) for l in open(TRACES)]
    # stratified cap 200/family = 1600 (v2 first attempt at batch8/seq768
    # ran 44min without finishing epoch 1 under GPU sharing; smaller
    # batch + 1 epoch + length grouping is the measured fix)
    import collections
    cnt, capped = collections.Counter(), []
    for r in rows:
        if cnt[r["family"]] < 200:
            capped.append(r); cnt[r["family"]] += 1
    rows = capped; print("capped", len(rows), dict(cnt), flush=True)
    ds = DS(rows, tok)
    # length-grouped batches: sort by length, chunk, shuffle chunk order
    order = sorted(range(len(ds)), key=lambda i: len(ds.items[i][0]))
    chunks = [order[i:i + CFG["batch"]] for i in range(0, len(order), CFG["batch"])]
    random.shuffle(chunks)
    dl = DataLoader(ds, batch_sampler=chunks,
                    collate_fn=lambda b: collate(b, tok.pad_token_id))
    model = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.bfloat16).cuda()
    model.config.use_cache = False
    model = get_peft_model(model, LoraConfig(
        r=CFG["r"], lora_alpha=CFG["alpha"], lora_dropout=CFG["dropout"],
        target_modules=CFG["targets"], task_type="CAUSAL_LM"))
    model.print_trainable_parameters()
    steps = math.ceil(len(dl) / CFG["grad_accum"]) * CFG["epochs"]
    opt = torch.optim.AdamW((p for p in model.parameters() if p.requires_grad),
                            lr=CFG["lr"], weight_decay=0.0)
    sched = get_cosine_schedule_with_warmup(opt, int(0.05 * steps), steps)
    print(f"train={len(ds)} opt_steps={steps} cfg={CFG}", flush=True)
    t0, losses = time.time(), []
    for epoch in range(CFG["epochs"]):
        model.train(); opt.zero_grad(); run, nb = 0.0, 0
        for i, (ids, lab, attn) in enumerate(dl):
            out = model(input_ids=ids.cuda(), labels=lab.cuda(), attention_mask=attn.cuda())
            (out.loss / CFG["grad_accum"]).backward()
            run += out.loss.item(); nb += 1
            if nb % 50 == 0:
                print(f"  micro {nb}/{len(dl)} loss {run/nb:.4f} elapsed {time.time()-t0:.0f}s", flush=True)
            if (i + 1) % CFG["grad_accum"] == 0 or i + 1 == len(dl):
                torch.nn.utils.clip_grad_norm_(
                    (p for p in model.parameters() if p.requires_grad), 1.0)
                opt.step(); sched.step(); opt.zero_grad()
        losses.append(round(run / nb, 4))
        print(f"epoch {epoch+1}/{CFG['epochs']} mean_loss={losses[-1]} elapsed={time.time()-t0:.0f}s", flush=True)
        model.save_pretrained(HERE / "adapter-traces"); tok.save_pretrained(HERE / "adapter-traces")
    json.dump(dict(cfg=CFG, base=BASE, traces=TRACES, train_n=len(ds),
                   epoch_losses=losses, wall_s=round(time.time() - t0, 1)),
              open(HERE / "results/train_traces_config.json", "w"), indent=1)
    print("DONE", losses, f"{time.time()-t0:.0f}s")

if __name__ == "__main__":
    main()
