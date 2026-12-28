Saved

Collapse section P5 hostile referee report: three strongest claims

?

Dec 28, 2026

@

Casey

Collapse section Referee's summary

No claim is dead outright, and none survives as worded. Each headline measures a property the apparatus was built to have, and compares it against a baseline that was always going to lose.

The hysteresis, the bit-identity and the type-I control are all real. What is missing in each case is the experiment that could have come out the other way. I flag every assumption I add about the apparatus under the claim it affects. Where I am wrong about the apparatus, the attack weakens and I say how.

Collapse section Claim 1: relam, "reset restores state, not behaviour"

Collapse section A. The attack

The hysteresis is a bathtub, not a memory.

The governor charges admitted jobs to a ledger with fixed capacity (? + H = C = 6000) and refuses on that ledger. A down sweep followed by an up sweep over the same ledger runs the second branch with less headroom than the first. Any decision rule that reads a non-decreasing stock will show this, and the size of the gap is set by one ratio: total charge spent in the first branch divided by C. That is a knob, not a discovery.

The reset numbers point the same way. At strict ? the wiped ledger refuses 0% and the up branch refuses 100%. The simplest reading is that strict ? bites only when the ledger is full, so refusal is a function of ? and ledger fill and nothing else. On that reading, reset restores state

and

behaviour: a wiped ledger behaves exactly like a fresh one. The comparison that tests the slogan is reset against the fresh first point of the first sweep at the same ?. The report compares reset against the two sweep branches instead, neither of which was at a fresh state. Differing from both is what a memoryless rule predicts.

Temperature 0 turns the LLM into a fixed price list.

With bit-identical outputs, each of the 160 prompts has one fixed token cost. Each substrate is then a deterministic accounting simulation over a fixed cost vector, and the bootstrap  measures how the peak gap moves when you resample prompts, not run-to-run noise. Clearing a 3 kill threshold shows the accounting has a lot of memory relative to prompt mix. It cannot show anything about the world, because nothing random is left to be wrong about.

Three substrates are one experiment.

The gap ordering (Thor 85, ProArt 50, Orin 40 pp) is what you would expect if the larger model writes longer answers and fills the ledger faster. If so, the three models are three cost distributions fed into one mechanism, not three replications.

The peak is a max over ? steps.

Peak gaps of 85.0, 50.0 and 40.0 pp are round numbers, which suggests few probes per ? step. If the bootstrap  is computed at a fixed ? rather than with the argmax re-chosen in each replicate, it understates the noise of the statistic actually reported.

The training analogue has a time confound.

At matched learning rate the second branch has trained for more steps, so a lower loss (gap -1.28) is what extra training gives you. The cap on the ladder was chosen after the uncapped top rung went chaotic. That was disclosed, but it means the protocol was tuned after seeing data.

Assumptions this attack rests on:

R1. The governor refuses as a function of ? and ledger fill (?_c / C_c or H_c), and admitted jobs are charged by token cost.

R2. Nothing other than the ledger carries over between sweep steps. If the serving stack carries queue backlog, cache state or thermal throttling, the attack's "memoryless" reading is the thing in question.

R3. Few probes per ? step, inferred from the round peak values.

Collapse section B. The settling experiment

State-restore test.

On each substrate, snapshot the ledger at every ? step of both branches. For each snapshot, cold-start a fresh governor and model server (caches dropped, process restarted), restore the snapshot, set the same ?, and present the same probe slice, 5 repetitions. Call the difference from the original branch (?). Also compare the reset arm against the fresh first point of the first sweep at every ?. As a diagnostic, rerun the sweep at C = 3000, 6000 and 12000.

For the training analogue, the matching control is a step-matched fresh run: train from scratch for the same number of steps, ending at the same learning rate, and compare its loss with the down branch.

Collapse section C. Verdict: NARROWED

What survives: the governor shows large, reproducible, ledger-driven hysteresis. At matched ?, refusal differs between branches by 40 to 85 pp on three model substrates, far above prompt-resampling noise, so ? alone does not determine behaviour. That is a useful engineering fact about a resource governor.

The narrower claim to make: "Behaviour is a function of threshold and ledger state. Wiping the ledger returns the governor to its fresh operating point, not to either branch." Stop calling it a theory fact, stop saying "reset restores state, not behaviour" until the state-restore test shows memory outside the ledger, and stop counting the three models as independent replications.

Collapse section Claim 2: exact-lattice training is bit-identical across devices

As worded, this is a claim about nothing.

A program that uses only integer operations with defined widths, defined rounding and no undefined behaviour gives the same bits on every conforming machine. That is a property of the language, checkable by reading the code. Five devices running it and agreeing is a conformance test of the toolchain, not evidence about lattice training. Integer addition is also associative, so even a parallel reduction cannot change the answer. Bit-identity was guaranteed before the first run.

The five devices are probably one implementation.

All five are 64-bit application processors on two instruction sets. If they ran the same source in the same language (I assume Python or numpy int64), the agreement tests that interpreter's integer semantics five times. A 42-bit state fits in a native 64-bit word everywhere, so no device was ever asked to do the arithmetic differently.

The fp32 contrast is a choice of harness, not a property of fp32.

fp32 differs across CPUs because of reduction order, fused multiply-add contraction, SIMD width, thread count and the platform's maths library. Fix the order, turn contraction off, run single-threaded and bundle one maths library, and fp32 is bit-identical across these CPUs too. Showing that the default fp32 arm drifts compares a deterministic integer program with a nondeterministic float program, which is the result you designed in.

The spec may be whatever the reference code does.

Adam needs a square root and a division. Integer square root and integer division of negative numbers round differently across languages: C truncates toward zero, Python floors. If the written specification does not fix those rounding rules, the checksum c5f49c25a695a2e6 belongs to one implementation, not to "the lattice".

Reproducible is not correct.

Carry-Adam tracks fp32 within 2 to 5% only to step 1000, then stops at a loss of 2.61e-5 against fp32's 1.32e-7, about 200 times higher. The refused and applied counts (63,376,892 and 44,182,397) imply roughly 10,756 parameter updates per step, so a model of about 10,000 parameters, and about 59% of all updates refused. The method reproduces the same stalled answer everywhere, on a toy-sized model.

L1. All five runs used one implementation, in one language, on 64-bit native integers.

L2. The run was single-threaded with a fixed update order.

L3. One update is counted per parameter per step, so refused plus applied divided by 10,000 steps is the parameter count.

Order-independence and second implementation.

Write a second implementation from the written spec only, in a different language (C on the host, and multiword 32-bit arithmetic on the board's microcontroller for at least the first 100 steps). Run both with 1, 4 and 16 threads and two data-parallel shard layouts on at least two instruction sets. Alongside, run a deterministic fp32 arm (fixed order, contraction off, one bundled maths library) under the same variations.

What survives: the engineering result is real and useful. The non-trivial version is the one the programme actually needs, and it has not yet been shown.

The narrower claim to make: "A fully specified integer-lattice Adam variant, with every rounding rule defined, gives the same 64-bit checksum on five CPUs across two instruction sets. Its sums are order-independent, so the result cannot depend on reduction order, and a 32-bit verifier can recompute it." Make the last sentence only after the settling experiment passes. Stop presenting fp32's drift as inherent, and stop implying a competitive trainer: the representability floor is 200 times fp32's on a model of about 10,000 parameters.

Collapse section Claim 3: anytime-valid fleet monitoring beats peeked naive tests by an order of magnitude

The baseline is the textbook counter-example.

That repeatedly testing a fixed-sample z-test inflates type-I error has been known since Armitage, McPherson and Rowe (1969). With unlimited peeking the inflation goes to 1, so 0.531 is set by how long you let the peeked test run, not by anything the e-process does. Stretch the horizon and the "order of magnitude" grows; shorten it and it shrinks. The fleet number (0.934) is the same effect plus multiplicity with no correction at all: across K devices it is roughly 1 - (1 - p)^K.

To be fair about who deploys it: uncorrected peeking was common practice on A/B testing dashboards, which is why some vendors moved to always-valid p-values (Johari and colleagues, around 2015 to 2017). So the baseline describes naive practice accurately. As a scientific comparator it is still a straw man, because no one designing a monitor today would pick it.

The type-I result is guaranteed, so it cannot be a finding.

Ville's inequality bounds the false-alarm probability of a valid e-process by  under its null. Measuring 0.026 to 0.037 at  = 0.05 checks that the implementation is not broken. It also shows the e-process is conservative, which costs detection speed.

Power is missing.

A monitor that never alarms has type-I error 0. Nothing reported says how fast the e-process detects a real fault compared with a competent sequential method at the same false-alarm rate: CUSUM, Wald's SPRT, mixture SPRT, or a group-sequential design with alpha spending (Pocock, O'Brien-Fleming).

The simulations may be drawn from the e-process's own null.

Validity holds when the null is the one the e-process was built for. Real fleet telemetry is autocorrelated, heavy-tailed and drifting, and the baseline is usually estimated from the data. Under those conditions an e-process built for independent observations can lose its guarantee. If the regimes were simulated as independent draws from the assumed null, the apparatus manufactured the 0.026 to 0.037.

The sub-claim you refuted deserves credit.

Publishing that e-BH does not beat Holm (0.58x, not 2 to 10x) is the strongest sign of integrity in the programme. The comparison was also odd from the start, since e-BH controls false discovery rate and Holm controls family-wise error.

M1. The regimes were simulated with independent observations from the null the e-process assumes.

M2. The peeked z-test was run with a fixed horizon and no alpha spending, and the fleet baseline had no multiplicity correction.

M3. No detection-delay or power comparison exists yet. If one exists, it should be the headline.

References here are from memory and were not opened.

Head-to-head against competent sequential methods.

Use the same streams for every method: independent Gaussian, AR(1) with ? = 0.5, Student-t with 3 degrees of freedom, and a replay of real fleet telemetry with injected faults. Compare the e-process with CUSUM calibrated to the same false-alarm rate, mixture SPRT, and O'Brien-Fleming alpha spending on the same peek schedule. At fleet level, compare against Holm applied to always-valid p-values. Measure type-I error over 10,000 null streams per regime (Monte Carlo error about 0.004), and median detection delay for mean shifts of 0.25, 0.5 and 1.

Collapse section C. Verdict: NARROWED, headline dead

What survives: the implementation keeps type-I error at or below nominal under continuous monitoring (0.026 to 0.037 at  = 0.05; fleet 0.035), and the self-refutation of the e-BH sub-claim stands.

The narrower claim to make: "Our e-process monitor holds its nominal false-alarm rate under continuous monitoring in the regimes we simulated, at fleet scale. Its detection speed against CUSUM, mixture SPRT and alpha spending, and its validity under autocorrelated telemetry, are untested." Stop saying it beats naive tests by an order of magnitude. That sentence describes the well-known failure of the baseline, not a property of the method.

Collapse section What the verdicts undercut in the earlier pieces

C3 pre-registration, completeness:

the wiped arm predicts _W = 0, which bets that wiping the ledger restores behaviour. That is the opposite of the strong reading of "reset restores state, not behaviour", so the paper cannot keep both. The pre-registration sides with my narrowed reading.

C3 pre-registration, the accounting term:

under the bathtub reading, ?_u (consumption pressure) will carry most of the prediction. K0 fires only if all three constants are zero, so a fit with ?_? = ?_? = 0 would confirm C3 as "fuller ledgers refuse more". If it is not yet filed, consider a kill condition for that; if it is, report it prominently.

C3 pre-registration, noise floor:

with a deterministic governor (S5), the D0 null pairs should give _U = 0, so _U becomes pure probe-resampling noise and C1's "large against board-to-board noise" is partly guaranteed. The swap and scrambled-ledger controls (C6, C7) are where the real risk lies.

C3 pre-registration, exact weights (S1):

unaffected. Replaying integer deltas on one board model needs only the trivial form of claim 2.

P1 UFC formalism:

its e-detectors and falsification tests E1 to E6 inherit claim 3's open question about validity under autocorrelated data. The premise-2 sign flag is unaffected and still cancels in C3.

P3 self-audit protocol:

the domestication alarm's median of day 41 comes from a simulation under the detector's own model, with no CUSUM comparison. Same caveat as claim 3.

P4 first-week programme:

the Q6 host twin and verifier is the natural place for claim 2's second implementation, and claim 1's state-restore test fits in one day on board #1 using the relam harness port.

Collapse section The most damaging sentence

"Every headline result in this programme is a property the authors built into their apparatus and then measured: hysteresis from an accumulator the governor reads, bit-identity from integer arithmetic, and false-alarm control from Ville's inequality, each set against a baseline chosen to lose."

Is it true?

Of the three claims as currently worded, largely yes. Each headline is guaranteed, or nearly guaranteed, by construction, and each comparison is against a default (sweep branches, default fp32, a peeked z-test) rather than the strongest alternative.

Of the programme, no. Three things in it could have failed and were not built in: the sizes of the effects (85 against 40 pp, a loss floor 200 times fp32's), the published refutation of the e-BH sub-claim, and the C3 pre-registration, whose swap, scrambled-ledger and held-out-design controls can kill it. Guaranteed properties are what an audit system should have. The fix is to stop presenting them as discoveries and lead with the tests that could have broken them, starting with the three settling experiments above.

Write a hostile referee report on our three strongest claims

All three claims come out narrowed. Claim 3's order-of-magnitude headline is dead, and each claim has a settling experiment with the numbers that would flip either side.

PROBLEM P5 - HOSTILE REFEREE REPORT ON OUR THREE STRONGEST CLAIMS

You are the referee who wants these claims dead. Not balanced, not constructive-first: attack. For each claim: where exactly is the soft underbelly, what is the strongest alternative explanation of the same numbers, and what single replication or control would settle it. If a claim survives your attack, say so and say why - a hostile referee who concedes nothing is as useless as a friendly one.

CLAIM 1 - RELAM / "RESET RESTORES STATE, NOT BEHAVIOUR" (promoted by us to "theory fact").

Evidence: a governor with a per-class ledger (?+H=C, capacity 6000) throttles LLM-serving jobs; sweep a threshold ? down then back up over the SAME ledger, plus a wiped-ledger reset arm. Thor (Qwen3-Coder-30B, 160 prompts, temp 0): refusal-rate gap at matched ? peaks at 85 percentage points (bootstrap  7.4 pp; pre-stated kill threshold 21.2 pp). ProArt (gemma2:2b, same protocol): peak gap 50.0 pp vs 19.76 pp threshold. Orin (SmolLM2-360M): peak gap 40.0 pp vs 21.5 pp threshold. Determinism controls bit-identical in all runs. Reset arm behaves as fresh on ledger state but its operating point differs from BOTH sweep branches (e.g. at strict ?: reset 0% refusal vs up-sweep 100%). Training-side analogue (tiny transformer, LR sweep, capped ladder): gap -1.280  0.030 (Thor), -1.274  0.019 (Orin), ProArt supported; the uncapped ladder's top rung was chaotic and killed one earlier run - disclosed.

CLAIM 2 - EXACT-LATTICE TRAINING IS BIT-IDENTICAL ACROSS DEVICES.

Evidence: a carry-Adam trainer in exact integer lattice arithmetic (Q24/Q40 fixed-point state, 42 bits), 10,000 steps, pinned config: checksum c5f49c25a695a2e6 and identical refusal/applied counts (63,376,892 / 44,182,397) on five devices - Thor (ARM, Jetson), Oracle (ARM, Ampere cloud), a local VM (x86), ProArt (x86, fastest at 38.0 s), Orin (ARM). The fp32 arm of the same harness is NOT bit-identical across devices. Carry-Adam tracks fp32 loss within 2-5% to step 1000, then floors at 2.61e-5 vs fp32's 1.32e-7 (a representability floor - disclosed as a limitation, not hidden).

CLAIM 3 - ANYTIME-VALID FLEET MONITORING BEATS PEEKED NAIVE TESTS BY AN ORDER OF MAGNITUDE.

Evidence: e-process monitoring under continuous peeking: type-I error 0.026-0.037 across regimes vs 0.531 for a peeked z-test at the same nominal ; fleet-level false-alarm 0.035 vs 0.934. One sub-claim was REFUTED by our own runs and the paper narrowed: e-BH does NOT beat Holm by 2-10x (measured 0.58x) - we published the refutation ourselves.

For each claim deliver:

A. THE ATTACK. The strongest specific objection - not "small n" hand-waving; name the mechanism by which our apparatus could manufacture this result (e.g. for Claim 1: is the "reset arm differs" result just ledger-size/state confounds? is temp-0 determinism doing hidden work? for Claim 2: is bit-identity trivially guaranteed by integer arithmetic and therefore a claim about nothing - what would make it non-trivial, and did we show that part? for Claim 3: are the baselines strawmen - who actually deploys a peeked z-test uncorrected?).

B. THE SETTLING EXPERIMENT. One replication/control per claim that would decide between our reading and yours, with the numbers that would flip YOU to our side and the numbers that should flip US to yours.

C. VERDICT. SURVIVES / NARROWED (state the narrower claim we should be making) / DEAD (state what we should stop saying).

End with: the single most damaging sentence a hostile reviewer could write about the whole programme, and whether it is true.

Today 4:48 PM

I've written the P5 referee report as a Claude Doc:

. Each claim survives only in a narrower form, and the headline of Claim 3 doesn't survive at all.

Claim 1, relam (narrowed):

Claim 2, bit-identical training (narrowed):

Claim 3, e-process monitoring (narrowed, headline dead):

The most damaging sentence: "Every headline result in this programme is a property the authors built into their apparatus and then measured, each set against a baseline chosen to lose." That's largely true of the three claims as worded. It isn't true of the programme, because the C3 pre-registration and your published e-BH refutation are real tests that could have failed.

The assumptions I added about your setup are listed under each claim. The one most worth checking is whether the governor refuses based only on ? and how full the ledger is.

One knock-on for C3: its wiped-ledger test bets that wiping the ledger restores behaviour. That's the opposite of the strong reading of the relam slogan, so the paper can't keep both.

The references for Claim 3 are from memory; I didn't open them.

Page

Only you