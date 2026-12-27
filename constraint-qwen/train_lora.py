#!/usr/bin/env python3
"""LoRA SFT proof run: Qwen3-0.6B base, completion-only loss on the
3-line answer schema. Small batch / low priority: shares GPU with the
thor_math_queue experiment loop (never evicted)."""
import json, math, pathlib, time, random
import torch
from torch.utils.data import DataLoader, Dataset
from transformers import AutoModelForCausalLM, AutoTokenizer, get_cosine_schedule_with_warmup
from peft import LoraConfig, get_peft_model

BASE = "/home/caseydigennaro/models/Qwen3-0.6B-BF16"
HERE = pathlib.Path(__file__).parent
CFG = dict(r=16, alpha=32, dropout=0.05, lr=2e-4, epochs=3, batch=8,
           grad_accum=2, max_len=256, seed=20261226,
           targets=["q_proj", "k_proj", "v_proj", "o_proj",
                    "gate_proj", "up_proj", "down_proj"])

class DS(Dataset):
    def __init__(self, rows, tok):
        self.items = []
        for r in rows:
            p = tok(r["prompt"], add_special_tokens=False)["input_ids"]
            c = tok(r["completion"], add_special_tokens=False)["input_ids"] + [tok.eos_token_id]
            ids = (p + c)[:CFG["max_len"]]
            labels = ([-100] * len(p) + c)[:CFG["max_len"]]
            self.items.append((ids, labels))
    def __len__(self): return len(self.items)
    def __getitem__(self, i): return self.items[i]

def collate(batch, pad_id):
    m = max(len(x[0]) for x in batch)
    input_ids, labels, attn = [], [], []
    for ids, lab in batch:
        pad = m - len(ids)
        input_ids.append(ids + [pad_id] * pad)
        labels.append(lab + [-100] * pad)
        attn.append([1] * len(ids) + [0] * pad)
    return (torch.tensor(input_ids), torch.tensor(labels), torch.tensor(attn))

def main():
    torch.manual_seed(CFG["seed"]); random.seed(CFG["seed"])
    tok = AutoTokenizer.from_pretrained(BASE)
    if tok.pad_token is None: tok.pad_token = tok.eos_token
    rows = [json.loads(l) for l in open(HERE / "data/train.jsonl")]
    ds = DS(rows, tok)
    dl = DataLoader(ds, batch_size=CFG["batch"], shuffle=True,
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
    print(f"train={len(rows)} opt_steps={steps} cfg={CFG}", flush=True)
    t0, step, losses = time.time(), 0, []
    for epoch in range(CFG["epochs"]):
        model.train(); opt.zero_grad(); run, nb = 0.0, 0
        for i, (ids, lab, attn) in enumerate(dl):
            out = model(input_ids=ids.cuda(), labels=lab.cuda(),
                        attention_mask=attn.cuda())
            (out.loss / CFG["grad_accum"]).backward()
            run += out.loss.item(); nb += 1
            if (i + 1) % CFG["grad_accum"] == 0 or i + 1 == len(dl):
                torch.nn.utils.clip_grad_norm_(
                    (p for p in model.parameters() if p.requires_grad), 1.0)
                opt.step(); sched.step(); opt.zero_grad(); step += 1
        losses.append(round(run / nb, 4))
        print(f"epoch {epoch+1}/{CFG['epochs']} mean_loss={losses[-1]} "
              f"elapsed={time.time()-t0:.0f}s", flush=True)
        model.save_pretrained(HERE / "adapter")  # checkpoint each epoch
        tok.save_pretrained(HERE / "adapter")
    json.dump(dict(cfg=CFG, base=BASE, train_n=len(rows), epoch_losses=losses,
                   wall_s=round(time.time() - t0, 1)),
              open(HERE / "results/train_config.json", "w"), indent=1)
    print("DONE", losses, f"{time.time()-t0:.0f}s")

if __name__ == "__main__":
    main()
