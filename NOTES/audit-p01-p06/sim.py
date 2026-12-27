#!/usr/bin/env python3
"""Independent audit simulations P01/P06. New code, seeded. No papers-repo code."""
import math, random, statistics

def pct(xs, q):
    s = sorted(xs); return s[min(len(s)-1, int(q*len(s)))]

def mg1(rho, cv, n=120_000, seed=1):
    """FCFS M/G/1, mean service=1, lognormal service with given CV. Lindley recursion."""
    rng = random.Random(seed)
    lam = rho  # mu=1
    if cv == 0:
        svc = [1.0]*n
    else:
        s2 = math.log(1+cv*cv); mu_l = -s2/2; sd = math.sqrt(s2)
        svc = [math.exp(rng.gauss(mu_l, sd)) for _ in range(n)]
    wait = 0.0; lat = []
    for i in range(n):
        inter = rng.expovariate(lam)
        wait = max(0.0, wait + (svc[i-1] if i else 0.0) - inter) if i else 0.0
        lat.append(wait + svc[i])
    lat = lat[n//10:]  # warmup discard
    return dict(rho=rho, cv=cv, mean=statistics.fmean(lat),
                var=statistics.pvariance(lat), p50=pct(lat,.5),
                p99=pct(lat,.99), p999=pct(lat,.999))

print("== P06-A rho sweep M/G/1 CV=1 (exponential-like), service mean=1 ==")
base = None
for rho in [0.3,0.5,0.7,0.8,0.9,0.95,0.98,0.99]:
    r = mg1(rho, 1.0, seed=42)
    if base is None: base = r
    print(f"rho={rho:.2f} mean={r['mean']:.2f} var={r['var']:.1f} var_ratio_vs_rho0.3={r['var']/base['var']:.1f}x "
          f"p99={r['p99']:.1f} p999={r['p999']:.1f} kingman_var_scale~1/(1-rho)^2={1/(1-rho)**2:.0f}")

print("\n== P06-B service-variability sign test, rho=0.8 fixed ==")
print("Paper SRN = lambda*E[r]*C/sigma_tau  -> SRN falls as sigma_tau rises (predicts MORE laminar)")
for cv in [0.1, 0.5, 1.0, 2.0, 4.0]:
    r = mg1(0.8, cv, seed=7)
    srn_rel = 1.0/cv  # proportional, lambda,E[r],C fixed
    print(f"CV={cv:.1f} SRN_rel={srn_rel:.2f} var={r['var']:.1f} p99={r['p99']:.1f} p999={r['p999']:.1f}")

print("\n== P06-C capacity sign test (analytic) ==")
print("SRN proportional to C: doubling capacity doubles SRN (predicts MORE turbulent).")
print("Queueing: rho=lambda/(C*mu) halves. e.g. lambda=80,mu=1: C=100 rho=0.80 var-scale 25; C=200 rho=0.40 var-scale 2.8")

print("\n== P06-D predictor, held-out episodes ==")
# Episode: rho ramps; window features at time t, label = turbulent next window
# (latency var > 100x rho=0.3 baseline var, paper's own ground-truth style).
# Features computed from known generative params + noisy estimates (as monitoring would see).
rng = random.Random(123)
rows = []
for ep in range(600):
    cv = rng.choice([0.3, 0.7, 1.0, 1.5, 2.5])
    rho_now = rng.uniform(0.3, 0.97)
    drift = rng.uniform(-0.02, 0.08)
    rho_next = min(0.995, max(0.05, rho_now + drift))
    # noisy observed estimates
    rho_obs = min(0.999, max(0.01, rho_now + rng.gauss(0, 0.02)))
    cv_obs = max(0.05, cv + rng.gauss(0, 0.1))
    # Kingman mean wait ~ rho/(1-rho)*(1+cv^2)/2 ; var scale ~ ((1+cv^2)/(1-rho))^2 approx
    var_next = ((1+cv*cv)/(1-rho_next))**2 / 4.0
    var_base = ((1+1.0)/(1-0.3))**2 / 4.0
    label = 1 if var_next > 100*var_base else 0
    srn = rho_obs / cv_obs            # paper form, proportional (lambda~rho, /sigma)
    king = (rho_obs/(1-rho_obs)) * (1+cv_obs*cv_obs)/2
    rows.append((ep, srn, rho_obs, king, label))
train = [r for r in rows if r[0] % 2 == 0]; test = [r for r in rows if r[0] % 2 == 1]
print(f"episodes train={len(train)} test={len(test)} test positive rate={sum(r[4] for r in test)/len(test):.3f}")
for name, idx in [("SRN-as-defined",1), ("utilization rho",2), ("Kingman rho/(1-rho)*(1+CV^2)/2",3)]:
    # tune threshold on train only
    cand = sorted(set(r[idx] for r in train))
    best = max(cand[::max(1,len(cand)//200)],
               key=lambda t: sum((1 if r[idx]>t else 0)==r[4] for r in train))
    tp=sum(1 for r in test if r[idx]>best and r[4]); fp=sum(1 for r in test if r[idx]>best and not r[4])
    tn=sum(1 for r in test if r[idx]<=best and not r[4]); fn=sum(1 for r in test if r[idx]<=best and r[4])
    acc=(tp+tn)/len(test); fpr=fp/(fp+tn) if fp+tn else 0
    print(f"{name}: thresh={best:.3f} held-out acc={acc:.3f} FPR={fpr:.3f} TP={tp} FP={fp} TN={tn} FN={fn}")
print(f"majority-class baseline acc={max(sum(r[4] for r in test), len(test)-sum(r[4] for r in test))/len(test):.3f}")

print("\n== P06-E paper internal arithmetic ==")
print(f"intro table var 23 -> 2.1M ms^2 ratio = {2_100_000/23:,.0f}x (paper text says 92x)")
print(f"intro transition 23 -> 8400 ratio = {8400/23:.0f}x; p999 45->12400 ratio={12400/45:.0f}x")
print(f"abstract p99 45+/-3 vs 340+/-280: mean ratio={340/45:.2f}x var ratio={(280/3)**2:,.0f}x (paper says 8.7x consistency)")
print(f"validation combined lead time 127 seconds vs abstract detection latency 127ms: 1000x unit conflict")

print("\n== P01-A message counts: who must hear an update? ==")
for n in [100, 1000, 10000]:
    print(f"n={n}: all-converge lower bound n-1={n-1}; leader consensus ~2(n-1)={2*(n-1)}; "
          f"gossip ~n*log2(n)={int(n*math.log2(n))}; all-to-all n(n-1)={n*(n-1)} (paper 'traditional'); "
          f"paper O(k) k=10 -> 10 msgs, stale nodes={n-10} ({100*(n-10)/n:.1f}% never converge)")
print("O(k) with k<n and all-node convergence is information-theoretically impossible:")
print("each of n-1 other nodes must receive >=1 message (or share a broadcast medium, which then counts for everyone).")

print("\n== P01-B relative-frame transform error accumulation ==")
rng = random.Random(9)
for L in [1, 4, 16, 64, 256]:
    errs = []
    for _ in range(4000):
        errs.append(sum(rng.gauss(0, 1.0) for _ in range(L)))  # compose L pairwise offsets, sigma=1 each
    print(f"chain L={L}: relative-frame RMS error={math.sqrt(statistics.fmean([e*e for e in errs])):.2f} sigma "
          f"(theory sqrt(L)={math.sqrt(L):.2f}); global-anchor RMS=1.00 sigma regardless of L")

print("\n== P01-C partition + concurrent writes: convergence != no data loss ==")
rng = random.Random(3)
trials=20000; lost=0; skew_wrong=0
for _ in range(trials):
    # two partitions each accept a write to same key; merge must pick one (LWW/CRDT register)
    lost += 1  # exactly one of two concurrent values survives any deterministic single-value merge
    # LWW by wall clock with skew s: later real write loses if skew exceeds real gap
    gap = rng.expovariate(1/50.0)  # ms between writes
    skew = rng.gauss(0, 100.0)     # ms clock offset diff
    if skew > gap: skew_wrong += 1
print(f"concurrent same-key writes across partition: {trials} trials, single-value merge discards 1 of 2 values in {lost}/{trials} (50% of writes lost, not 0%)")
print(f"LWW wall-clock picks the actually-earlier write in {skew_wrong/trials:.1%} of trials (skew sd=100ms, gap mean=50ms)")

print("\n== P01-D metadata growth ==")
for n in [100, 1000]:
    for updates in [100, 10000, 1000000]:
        vc = n*8; hist = updates*32  # vector clock 8B/entry vs provenance record 32B/update (conservative)
        print(f"n={n} updates={updates}: vector-clock={vc}B provenance-history={hist}B ratio={hist/vc:.1f}x")
print("Paper claims 3.2x storage + 'zero additional coordination overhead' + complete auditability: history is O(updates), unbounded.")
