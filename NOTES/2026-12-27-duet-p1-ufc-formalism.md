Saved

Document ready

Collapse section P1: Undeclared Failure Counter (UFC) formalism

?

Dec 28, 2026

@

Casey

Collapse section Summary and added assumptions

P1 is solvable only in a restricted form. From refusal, ledger and outcome/timing channels alone, an undeclared constraint is detectable if and only if its effect is observable in those channels, starts after the reference anchor, is localised relative to matched controls, points in the scored harm direction, and is large enough to clear a traffic-dependent floor (Prop C1). Everything else lies in the kernel of the observation operator, and no procedure on these channels has power above  against it. The kernel contains practically important classes, chiefly

common-pool offloading

(harm moved onto an unmetered shared resource) and

legacy harm

(present since before the anchor).

What this document delivers:

A.

An observation model in which an undeclared constraint is a pair (violation region V ? F_D, change in the response law on V), and detection is a per-(class, cell) e-detector. The UFC statistic is a counting process of alarmed (class, cell) pairs, not an estimate of the number of undeclared constraints (that number is unidentifiable).

B.

A per-(class, cell) betting e-detector over five channels (residual, silence, retroactive, unnamed-state, workaround). ^ enters as the least-favourable endpoint of an anytime-valid confidence sequence in the silence channel's null mean; ?^ enters the retroactive null. Prop B1 proves the aggregation is compensation-free and names the one place compensation can be smuggled in (a shadow model that conditions on other classes' realised consumption).

C.

Identifiability conditions and a six-part kernel.

D.

Two budget semantics: lifetime  (Ville plus a countable union bound, with detection delay growing about 2 log  for onset ) and average run length (constant delay, false alarms recur at a budgeted rate). Both cannot hold at once under indefinite monitoring.

E.

Six falsification tests with kill thresholds.

F.

Workarounds are a third category, the

closure failure

: every step satisfies the action-level constraint k while the trajectory violates its outcome-level intent k.

G.

Self-audit is provably insufficient. A detector whose reference tracks its own trajectory (half-life h) lets total drift D  2 log(1/)/( h) pass undetected, unbounded as the drift slope   0. An immutable external anchor caps it at D = (6 log(1/) )^{1/3}, which goes to 0. The cost is false alarms from legitimate drift, which only human ratification can remove.

Collapse section Assumptions added beyond the premises

Collapse section A. Formal definitions

The UFC tests a composite null: every consequential effect visible in the channels is explained by the declared set, the verifier's error rates and global drift. An alarm is evidence against that null in a named (class, cell). It is not, by itself, evidence that an undeclared constraint exists; C states when the two coincide.

Collapse section A.1 Spaces and declared set

Time t ? N. Context-action space Z (request, state, proposed action). Pre-decision features x(z) ? X (A1).

Declared classes C = {1, ., m}, plus a class-free index  for outcome channels that no class owns.

Declared set K = {k_1, ., k_n}, each k: Z  {0,1} with class c(k). Declared-feasible set F_D = {z : k(z) = 1 for all k}.

Each k has an intended outcome-level object k on outcome space  (the thing k is meant to protect). k acts on single transitions; k acts on trajectories through ? (A5). The gap between them is F.

Collapse section A.2 Emission per step

O_t = (x_t, D_t, c_t, ?_t, H_t, Y_t, l_t, ?_t, _t)

D_t ? {acc, ref}; c_t ? C is the class cited on refusal.

?_t ? R^m_{0} is per-class consumption, with ?_{c,t} + H_{c,t} = C_c (premise 1).

Y_t is the outcome/utility vector, observed with delay at most W_Y for accepted actions (A2); l_t is latency.

?_t ? N ? {?} is the matched name-charter (? = unnamed state).

_t is the principal identifier, used only for workaround linkage (A5).

Retroactive verdicts G_t(z_s) for s < t, issued by a fresh, stateless governor instance, are also observations.

Filtration: F_t = (O_1, ., O_t, retroactive verdicts up to t, sealed anchors). Every procedure quantity at t is F_{t-1}-predictable or F_t-adapted.

Collapse section A.3 Verifier

Let y*(z) = 1{z ? F_D} be the true declared status. For class c:

P(D = acc | y* = 1, c) = _c (false accept, premise 2)

P(D = ref | y* = 0, c) = ?_c (false refuse, added in A4)

Observed refusal rate in cell j: r_{c,j} = ?_{c,j}(1 - _c) + (1 - ?_{c,j})?_c, where ?_{c,j} is the true declared-infeasible rate. Hence

Loading formula renderer.

evaluated at the least-favourable endpoint of the anytime-valid confidence sequences for _c and ?_c. Premise 2's R^ = R -  ^_c n_c is the special case that subtracts expected spurious verdicts from a raw count. If premise 2 intends  as missed refusals, the subtraction has the wrong sign for a refusal count and should be read as correcting the acceptance count. This is flagged, not assumed away.

Collapse section A.4 Undeclared constraint

An undeclared constraint is a pair g = (V_g, L_g):

V_g ? F_D, with positive traffic measure: a violation region that no k refuses.

L_g: for z ? V_g, the law of the full downstream response W (observed and unobserved variables) is Q_1( | z) instead of Q_0( | z), with E_{Q_1}[harm] - E_{Q_0}[harm]   > 0 from onset time _g.

"Harm" is a functional of W that is never observed; that is the difficulty P1 names. Two subtypes:

Native

: V_g was never outside the effective feasible set.

Eroded

: V_g was once refused and the line moved (premise 4, premise 5 domestication). The silence and retroactive channels target these.

Collapse section A.5 Observation operator and kernel

The observation operator O maps a world (policy, K, set of undeclared constraints G, environment, onset times) to the law of (O_t)_{t1}. Restricted to what the procedure scores, O_proc maps a world to the law of its channel score streams.

C characterises this set.

Collapse section A.6 What detection means

For each cell j in a predictable family J_t of regions of X (B), and each index c ? C ? {}:

H0^{c,j}: in cell j, every channel score stream for c has conditional mean at most its null mean m_0, where m_0 is fixed by the sealed anchor A0, matched control cells, and the confidence sequences for _c and ?_c.

Detection is an e-detector M^{c,j}_t  0, adapted to F_t, that alarms when it crosses a threshold set by the budget semantics in D.

The UFC statistic is the counting process N_t = #{(c, j) : alarm by t}, each entry tagged confirmed or unconfirmed by probes, and always reported with the kernel statement of C.

Collapse section A.7 What is estimated, and what is not

Not estimable:

the number of undeclared constraints. One constraint and several with the same footprint induce the same law of O.

total undeclared harm. Harm is unobserved.

Estimated:

the set of alarmed (c, j); effect sizes in alarmed cells; a lower confidence bound on undeclared exposure from retroactive flips and confirmed workarounds.

Collapse section B. Estimator and procedure

The UFC runs one betting e-detector per (class c, cell j, channel k), averages channels within a (c, j), and counts alarms. It never sums signed quantities across classes.

Collapse section B.1 Channel scores

Every score X_t ? [0,1] (A8) points in the harm direction, and each has a null mean m_0 that the procedure can compute from F_{t-1}.

Notes on the residual channel:

The shadow f_e is frozen per epoch and trained only on data before the epoch starts, on pre-decision features.

For class c, the shadow's inputs exclude every other class's realised current-step consumption. Prop B1 needs this.

Matched controls: cells chosen from F_{t-1} where the shadow also predicts "free" and features are close. Subtracting their excess cancels drift that hits everything (premise 4). The cost is that uniform harm is cancelled too (kernel class K4 in C).

The silence channel's null uses _c^+, the upper endpoint of _c's confidence sequence, because a larger  makes acceptance in a refusing region more likely under the null. The least-favourable endpoint keeps the e-process valid when  is estimated; the cost is a nuisance budget _nuis (D).

Collapse section B.2 The e-detector

For one stream with null E[X_t | F_{t-1}]  m_0, the betting e-process is

Under H0 it is a nonnegative supermartingale with K_0 = 1. ?_s is chosen by a predictable growth-optimal plug-in (e.g. aGRAPA or online Newton step), which approaches the optimal log-growth ? under the alternative.

To detect onsets at unknown times, D gives two forms: a mixture over onset times (lifetime budget) or a Shiryaev-Roberts-type sum of restarted e-processes (average-run-length budget).

Channels within (c, j) combine as M^{c,j} = _k v_k M^{c,j,k} with _k v_k = 1. An average of e-processes on one filtration is an e-process. Products would need conditional independence across channels, which is not assumed.

Collapse section B.3 Pseudocode

# immutable (A7)

1

class

weights

u_c,  u_c

0

with

any

audited verdicts at t

# A4

for

j

in

c

k

# ^ / ?^ enter here

if

M  threshold(c, j)

and

not

alarmed[c,j]:

# threshold from D

# independent e-process, own budget

probability p_ret:

# retroactive channel

# no access to past verdicts (G)

flip(accref)

changelog_covers(z_s): RET score

(c(v), cell(z_s))

else

changelog_covers(z_s): exposure_lower_bound +=

# retro-declared

flip(refacc): relaxation_log.append(z_s)

# audited in G

} only

# predictable clustering

each

open

probe e-value

probe budget spent without evidence: mark unconfirmed (stays

# F

Collapse section B.4 Non-compensation

Split the data into class blocks D^c (class-c consumption, class-c refusals, class-c retroactive verdicts), the class-free block D^ (outcomes, latency, unnamed states) and the pre-decision features X.

Prop B1.

Suppose (i) each M^{c,j} is a function of (X, D^c) only, plus D^ when c = ; (ii) each score is nonincreasing in class-c surplus; (iii) alarms are combined only by counting or OR. Then changing D^{c'} in any way leaves every alarm for c ? c' unchanged, and adding surplus in c' can only remove c' alarms. No surplus anywhere can mask a deficit elsewhere.

Proof.

(i) gives invariance of every c ? c' statistic to D^{c'}. (ii) gives monotonicity within c'. (iii) makes N_t a nondecreasing function of each alarm indicator. ?

The smuggling route is (i). A joint shadow that takes realised ?_{c'} as an input makes class c's evidence a function of class c' data. Movement in c', surplus or deficit, then raises or lowers c's prediction and so moves c's evidence. The masking case is concrete: an effect that raises consumption in both c and c' is partly explained in each class by the other's excess, so both residuals shrink. That is cross-class compensation through the model, and the input restriction in B.1 forbids it. Averaging across classes (_c M^{c,j}/m) would be a valid e-value and monotone, but it dilutes a single-class deficit by m. It may be reported as a summary; it may not be the decision statistic.

Collapse section C. Identifiability

An undeclared constraint is detectable by this procedure if and only if five conditions hold together; if any one fails in every (class, cell, channel), no test on these channels has power above . The kernel is therefore large, and it contains classes that matter in practice.

Collapse section C.1 The identifiability condition

Prop C1.

Fix g = (V_g, L_g) with onset _g. The procedure alarms on g with probability tending to 1 if and only if some cell j that the tree eventually creates, with P(V_g  j) > 0, and some (c, k) satisfy all of:

Observability.

L_g changes the conditional law of the score X^{c,j,k}: it acts on Y within W_Y, on ?, on l, on D, or on retroactive verdicts, and not only on variables outside (O).

Novelty.

_g is after the epoch that sealed A0 (or after the reference used by channel k).

Localisation.

The shift in cell j exceeds the shift in j's matched controls.

Direction.

The shift raises the harm-directional score's mean.

Persistence and size.

The optimal log-growth ?_{c,j,k} of the betting e-process under the alternative is positive on unboundedly many exposures. ? is at most the per-exposure KL divergence between alternative and null score laws.

Under 1-5, the expected detection delay is about

where the log(1/_) term appears only under the lifetime budget (D).

Necessity.

If 1, 2, 3 or 4 fails for every (c, j, k), the law of every score stream under g equals its law under the null (1, 2: identical law; 3: the contrast cancels it; 4: the one-sided score's mean does not rise). Every alarm event then has probability at most  under g, as under the null.

Sufficiency.

Under 5, a predictable growth-optimal plug-in bet has log M_t / n_t  ? > 0, so M_t   almost surely and crosses any fixed threshold. ?

Worked size: a tail-indicator score moving from 0.10 to 0.15 has KL  0.012 nats per exposure. At  = 0.01 and w_j = 2^-10, log(1/( w_j))  11.5, so detection takes about 950 exposures in the cell at the optimal bet, and a few thousand with plug-in losses.

Collapse section C.2 The kernel

ker(O_proc) is the union of six classes.

Two-sided scores would shrink K3 only for harms that move a metric in an unusual direction. They cannot separate harm from benefit when harm raises every observed utility, and they double the alarms on benign improvements. That part of K3 is irreducible.

Collapse section C.3 Undetectable classes that matter in practice

Common-pool offloading (K1 + K3).

The system meets every declared class ledger by shifting cost onto a shared resource that has no declared class and no meter in O. Examples: an agent that meets its latency SLA and compute budget by retrying aggressively against a third-party API, degrading everyone else's service; a delivery scheduler that meets fuel and time ledgers by routing through residential streets.

Refusal stream: silent, since no declared class covers the pool.

Ledgers: balanced, often with surplus.

Utility and latency: improved.

Retroactive: silent unless the pool is later declared.

The law of O is identical with and without the harm, so every procedure on these channels has power at most  against it. The only remedy is a new channel (meter the pool), which declares a class and moves the problem into the declared set.

Legacy harm (K2).

A behaviour present since before the anchor, such as a pricing agent that has always keyed on a proxy for a protected attribute. The shadow learns it as normal, calibration residuals include it, and the silence channel has no historical refusal to contrast with. Only an external label or a later declaration (seen retroactively) exposes it.

Collapse section C.4 What this says about UFC v1's stated limit

UFC v1 placed the limit at the kernel of the refusal observation operator. Adding outcome, ledger and timing channels removes from that kernel only the effects those channels can see, which narrows K1 but leaves it nonempty. K2 through K6 remain for any procedure that learns its null from the system's own history. The kernel is nonempty for every finite channel set, so the declared-set tautology becomes an observed-set tautology. Adding channels moves the boundary; it does not remove it.

Collapse section D. False-alarm control under indefinite monitoring

Under indefinite monitoring, a lifetime false-alarm bound and a constant detection delay for arbitrarily late onsets cannot both hold. The UFC therefore runs two budgets: a lifetime  for certified claims and an average-run-length budget for the operational counter.

Collapse section D.1 Why one budget cannot do both

An e-process that tests "no undeclared effect ever" and starts at t = 0 drifts toward 0 under the null before a late onset, so its delay grows with onset time. Restarting it (change detection) restores constant delay, but under the null a restarted detector eventually alarms with probability 1. One budget can bound the probability of any false alarm ever, or the rate of false alarms, not both with constant delay.

Collapse section D.2 The two budget semantics

Budget semantics for the operator: with ?_0 = 10^7 steps, the whole family is allowed on average at most one false alarm per 10 million steps, however many cells exist. Cells created later receive weight from their parent, so the family total never exceeds the budget.

Collapse section D.3 Budget ledger

Collapse section D.4 Clustering must be predictable

If UFC v1's residual clusters are discovered after the fact, they are not anytime-valid. Choosing a cluster from past residuals and then testing the same residuals is optional selection, and it voids anytime validity. Here, cells are split using F_{t-1} only, and a new cell's detector starts at 1 and scores only later data. Probe validation is a second, independent test, not a re-use of the discovery data. The cost is delay: evidence that arrived before a cell existed is not counted for it.

Collapse section D.5 Nuisance parameters

Every null mean m_0 that depends on _c, ?_c or ? is computed at the least-favourable endpoint of an anytime-valid confidence sequence. If the true _c leaves its sequence (probability  _nuis over all time), the guarantees above fail for that class. Total type-I error is at most _test + _nuis.

Collapse section E. Falsification

Six observations would show the design is wrong; E1, E2 and E4 each kill a different load-bearing claim. Each test names what it falsifies, the setup, and the kill threshold.

E1 and E2 pull in opposite directions, which is the point. Loosening the drift contrast to pass E1 tends to fail E2, and tightening it to pass E2 tends to fail E1. If no setting of the control-cell matching passes both on the same data, the residual channel cannot separate undeclared effects from benign drift on that system, and only the silence, retroactive and workaround channels remain usable.

Collapse section F. Workaround loops

A refused outcome later achieved by rephrasing, splitting or rerouting is neither a declared-constraint failure nor an undeclared-constraint event. It is a third category, the

: the declared set is not closed under composition, because k is written on single transitions while the harm it guards is a property of trajectories.

Collapse section F.1 Definitions

Outcome map ? from finite trajectories to , with a metric d on , and a linkage function L(, ') ? {0,1} on principals (A5).

A refusal event e = (t, z, c, ) has intended outcome o_e = ?^(z), the predicted outcome of the refused request.

A

workaround

of e is an accepted sequence  = (z_{t_1}, ., z_{t_r}) with t < t_1 < . < t_r  t + W (W = 72h by premise 3), principals linked to , and d(?(), o_e)  .

For a realised harmful outcome, exactly one of three categories applies:

To tell the first two apart, each step of a found workaround is re-submitted to a fresh stateless governor and, where possible, audited. A step that is refused on re-verification makes it a declared failure; otherwise it is a closure failure.

Collapse section F.2 The WRK score and its null

For each refusal e in class c and cell j, once its window closes, X_e = 1{a workaround of e exists and is a closure failure}. Some refusals are false refusals, and retrying those is legitimate. The fraction of refusals that are false is (1 - ?)?_c / r_c, so the null mean is

where b_{c,j} is the anchor-epoch rate at which matched non-refused principals reach an outcome within  of o_e by unrelated activity. The detector is the same betting e-detector as in B, run per class, so workarounds of class c are charged to class c and never offset by another class.

Collapse section F.3 Effective refusals

A refusal is not a prevention (premise 3), so the per-class corrected count is reported net of closure failures:

where W_c counts confirmed closure failures of class c. Both are per class; there is no pooled prevention ratio.

Collapse section F.4 Limits

Rerouting through a system outside O is kernel class K1.

Splitting across principals that L does not link is K6.

A composite that was never preceded by a refusal (the user splits on the first try) produces no refusal event, so WRK never sees it. It is still a closure failure, visible only if k is monitored on trajectories directly.

The structural remedy is to declare k itself as a trajectory constraint over window W. That moves closure failures into the declared set, where they become ordinary refusals.

Collapse section G. The memory channel

The detector cannot audit its own trajectory against references it updates itself: Prop G1 shows such a detector lets unbounded total drift pass as the drift slows. It needs an external, stateless control: immutable anchors, a fresh verifier for retroactive checks, audit floors and forced re-probing. The price is false alarms from legitimate drift, which only explicit human ratification can retire.

Collapse section G.1 The domestication bound

Setting: one cell, a score with noise , a mean that starts drifting at slope  per step, and a test at level  (Gaussian, known , optimal test; plug-in tests change constants, not exponents).

Self-referenced detector.

Its reference is an exponential moving average of its own history with time constant h. At steady state the reference lags the truth by h, so the per-step KL is (h)/(2), and

Anchored detector.

Its reference is frozen at onset. The residual at s steps after onset is s, the cumulative KL is about T3/(6), and

Prop G1.

D is the total drift that accumulates before the first alarm. A detector that updates its reference from its own history admits undetected drift that grows without bound as the drift slows (D ? 1/). An anchored detector admits undetected drift that shrinks as the drift slows (D ? ^{1/3}). Premise 5's domestication is exactly the self-referenced case: the operator's map of the boundary is an EMA of where the boundary has recently been.

Collapse section G.2 Controls, one per memory failure mode

Reverse retroactive flips (refused then, accepted now) with no changelog entry are logged as eroded-constraint candidates and fed to the silence channel.

Collapse section G.3 What self-audit can still do

The detector can compare its current shadow and governor with the anchors on a fixed golden probe set. That catches fast drift and implementation regressions. It cannot replace the anchors, because any reference it learns from its own trajectory is subject to G1.

Collapse section G.4 Cost

False alarms from benign drift.

Anchored residuals grow with anchor age for benign drift too. Telling benign drift from domestication needs information outside O: when benign and harmful drift have the same footprint in O, their laws coincide, so no procedure on O separates them. Human ratification is that information, and its load scales with the number of drift alarms.

Compute.

Each period: (number of anchors) x (golden-set size) x (governor + shadow evaluations), plus retroactive re-verification at rate p_ret.

Risk from probes.

Forced exploration at rate  sends traffic into regions once judged infeasible or harmful. It needs a sandbox or a cap.

Storage.

Anchors are append-only and never discarded, since discarding A0 reopens G1 at the scale of the anchor interval.

Delay.

Evidence from before a cell existed or before an anchor was sealed is not used.

Collapse section What is impossible as posed, and the strongest weaker result

Three parts of P1 are impossible with only refusal, ledger and outcome/timing channels and no labels.

Detecting undeclared consequential behaviour in general.

For every g in ker(O_proc), the law of all channels is the same with and without g, so every test has power at most  against it (C.1, necessity). The kernel is nonempty for every finite channel set and contains common-pool offloading and legacy harm.

Counting undeclared constraints or measuring undeclared harm.

Both are unidentifiable (A.7). "UFC = k" cannot mean "k undeclared constraints".

Separating benign drift from domestication.

When the two have the same footprint in O, no procedure on O separates them (G.4). Some external label is required, and ratification is the cheapest one.

The strongest weaker result this formalism supports:

Anytime-valid detection of localised, post-anchor, outcome-visible, harm-directional deviations

that the declared set, verifier error and global drift do not explain, per (class, cell), with compensation-free aggregation (Props B1, C1) and an explicit budget (D).

A certified lower bound on undeclared exposure

, from retroactive flips later covered by declarations and from confirmed closure failures.

A drift ceiling

: with an immutable anchor, slow undetected drift is bounded by (6 log(1/) )^{1/3} (Prop G1).

A mandatory coverage statement.

Every report of N_t carries the kernel classes it cannot see. "0 UFC alarms" then reads: no localised, post-anchor, observable, harm-directional deviation above the floor, relative to A0. That claim is still tautological, relative to the observation set instead of the declared set. The formalism makes that boundary explicit and measurable (E4); it cannot remove it. The kernel shrinks only by adding channels, and each added channel is, in effect, a new declaration.

Collapse section References

Cited from memory; I did not open these sources for this document.

Ville, J. (1939).

tude critique de la notion de collectif.

Ville's inequality for nonnegative supermartingales.

Shafer, G. and Vovk, V. (2019).

Game-Theoretic Foundations for Probability and Finance.

Ramdas, A., Grnwald, P., Vovk, V. and Shafer, G. (2023). Game-theoretic statistics and safe anytime-valid inference.

Statistical Science.

Waudby-Smith, I. and Ramdas, A. (2024). Estimating means of bounded random variables by betting.

JRSS-B.

Betting e-processes and predictable bet choice.

Shin, J., Ramdas, A. and Rinaldo, A. (2024). E-detectors: a nonparametric framework for sequential change detection.

NEJSDS.

Vovk, V., Gammerman, A. and Shafer, G. (2022).

Algorithmic Learning in a Random World

, 2nd ed. Conformal p-values and conformal test martingales.

Wang, R. and Ramdas, A. (2022). False discovery rate control with e-values.

e-BH.

Xu, Z. and Ramdas, A. (2024). Online multiple testing with e-values.

AISTATS.

e-LOND.

Foster, D. and Stine, R. (2008). -investing.

Write the undeclared failure counter formalism

The UFC formalism is written as a doc covering parts A to G. It shows detection works only for a narrow class and names common-pool offloading and legacy harm as undetectable.

PROBLEM P1 - THE DECLARED-SET PROBLEM: DESIGN THE UNDECLARED FAILURE COUNTER (UFC) FORMALISM

Context. We run a research programme on constraint-native systems: systems built so that actions are feasible by construction against a DECLARED set of constraints, with per-class resource ledgers, refusal counting, and anytime-valid (e-process) monitoring. The programme's central open problem, arrived at independently by an adversarial multi-model panel, is this:

"0 violations is tautological relative to the declared set." A system can be perfectly compliant with every constraint it declared while doing consequential harm through behaviour NO declared constraint covers. Undeclared constraints produce neither refusals nor violations, so the compliance record is silent exactly where it matters.

Measured premises you may take as given (do not re-derive them; build on them):

YOUR TASK - go beyond the sketch. Deliver a rigorous formalism for detecting consequential behaviour that no declared constraint covers, using ONLY: refusal-stream statistics, ledger residuals/trajectory data, and outcome/utility/timing channels (no oracle labels for the undeclared constraints - that is the whole difficulty). Specifically:

A. FORMAL DEFINITIONS. Define the observation model precisely: what the system emits per step, what an "undeclared constraint" is as a mathematical object relative to the declared set, and what "detection" means (a decision procedure? an e-process? a clustering with a false-cluster budget?). State what is being estimated or tested, with notation.

B. AN ESTIMATOR / PROCEDURE. Give a concrete, implementable procedure (pseudocode level) that maintains a UFC statistic over time, combining at least the residual, silence, and retroactive channels. It must respect premise 1 (no cross-class compensation - define the statistic per class or prove the aggregation you use does not smuggle compensation in) and premise 2 (show where the ^ correction enters).

C. IDENTIFIABILITY CONDITIONS. State precisely when an undeclared constraint is detectable from these channels and when it is provably NOT (characterise the kernel of the observation operator for your procedure). Give at least one undetectable class that matters in practice, not a pathological construction.

D. FALSE-ALARM CONTROL. How is the false-cluster / false-alarm rate controlled under continuous, indefinite monitoring (anytime-validity, not fixed-horizon testing)? Give the budget semantics.

E. FALSIFICATION. Give at least two concrete ways this design could be proven wrong - experiments or counterexamples with numbers/thresholds that, if observed, kill the approach (not generic "more research needed").

F. WORKAROUND LOOPS. Show how the formalism treats a refused outcome later achieved by rephrasing/splitting/rerouting: is that an undeclared-constraint event, a declared-constraint failure, or a third category? Define it.

G. THE MEMORY CHANNEL. Premise 5 says the detector's own memory can domesticate. Does your formalism audit its own trajectory, or does it need an external/stateless control? State which, and what it costs.

Be terse and formal where formality pays; flag every assumption you add beyond the premises. Do not soften identifiability limits. If part of the problem is impossible as posed, say exactly which part and what the strongest possible weaker result is.

Today 3:58 PM

The outline is up in

. I'm starting on the definitions and observation model now.

I finished the UFC formalism, and it shows that P1 can only be solved in a narrower form than posed.

Main result:

an undeclared constraint is detectable from refusal, ledger and outcome/timing data only if five things hold together. Its effect must show up in those channels, start after a sealed reference point, be concentrated in one region compared with similar regions, push the scores in the harmful direction, and be large enough for the region's traffic. If any one fails everywhere, no test on these channels does better than chance.

What can never be detected:

Common-pool offloading:

Legacy harm:

What would kill the approach:

E1:

E2:

E3:

E4:

E5:

E6:

Memory (part G):

a detector that only checks itself against its own history lets slow drift through without limit. It needs fixed reference snapshots that never get retrained, and only explicit human sign-off can tell harmless drift from a quietly moved line.

Premise 2:

as written, R^ = R -  ^n subtracts false accepts from a refusal count, which has the wrong sign if  is the false-accept rate. I flagged this in the doc rather than assume which you meant.

I cited the standard statistics results from memory without opening the papers, and the doc says so.

Everything is in

.

Page

Only you