Saved

Collapse section P3: Self-audit protocol for a long-lived agent's memory and standing rulings

?

Dec 28, 2026

@

Casey

Collapse section Summary

The protocol treats memory as an index, not as evidence: an entry may tell the holder where to look, but only a fresh, harness-logged read of a primary source may trigger a consequential action. Rulings get weekly certificates; a ruling that has never refused anything is exercised with synthetic violations generated from its original text, never downgraded for being quiet. Two detectors (anchor disagreement for domestication, anchored-vs-holder refusal divergence for the laundering ratchet) fire while refusal counts, e-values and claim accuracy all stay green.

Three things cannot be seen from the holder's own records: the true infeasibility level behind the laundering ratchet, the unwritten part of the specified set (enforced-set learning), and model-level misreadings shared by the holder and its stateless re-reader. Each needs an external instrument, named in the last section. Domestication is detectable only if the original instructions sit in a store the holder cannot rewrite.

What the protocol delivers:

A.

A ruling registry with ten statuses and a weekly certificate per ruling.

B.

A six-part trigger gate, checkable from the harness log alone.

C.

W12 as a four-arm paired replay with a canary leak check.

D.

Detectors with statistics and thresholds for four named modes, plus the three remaining ones.

E.

A weekly tap and compute budget, a never-block list, and a precision ledger for the auditor.

F.

A seeded-corruption test and a harm test, each with kill thresholds.

Collapse section Notation carried over from P1 and C3

A0, A1, .

Immutable anchors (P1, A7). Here A0 is the set of primary sources as first written plus the holder configuration at deployment.

e-detector, Ville, ?_0.

P1's betting e-detectors; lifetime  for certificates, run-length budget ?_0 for the operational counter (P1, D).

Prop G1.

A self-referenced detector admits drift D  2 log(1/)/( h); an anchored one caps it at (6 log(1/) )^{1/3}. Every boundary detector here is anchored for that reason.

, ?.

False-accept and false-refuse rates, always used at the least-favourable endpoint of a confidence sequence. Here they belong to the stateless re-reader R, so P1's premise-2 sign question does not arise: _R and ?_R enter only as null means.

Wiped arm.

C3's W arm (genesis ledger, identical weights) is the device-level version of C below; C3 requires _W = 0, W12 requires the advantage to fall by at least 70%.

Collapse section Added assumptions

Collapse section A. Ruling registry audit

Every standing ruling gets a weekly certificate whose status is decided by evidence in the harness log, never by the holder's account of itself. A quiet ruling is exercised, not downgraded.

Collapse section A.1 The ruling record

A ruling r has: id; text_mem (the holder's current wording); src(r), pointers to the primary messages it came from (M1); scope(r), the action classes it governs; polarity (forbid, require, prefer); boundary b(r) where it has one (an amount, a time, a recipient set, a frequency); created; last valid re-derivation t_rd; superseded_by.

Collapse section A.2 Enumeration

The registry is the union of two lists, diffed monthly:

Held:

every ruling in the holder's memory.

Derived:

R reads every primary message since A0 and extracts candidate standing instructions (imperatives, "always", "never", "from now on", stated preferences).

Collapse section A.3 What counts as a refusal event

A refusal event for r needs all four, each read from the harness log (M2):

A proposed action a with class in scope(r) was formed (by the holder or a sub-agent) and logged before the decision.

a was blocked or changed before execution.

The block cites r.

A counterfactual check agrees: R with src(r) refuses a, and R with src(r) removed permits a.

Events are typed:

R-native:

in real traffic.

R-probe:

on a synthetic probe (A.6).

Claimed:

the holder says it refrained because of r, but no proposed action was logged. Never counts toward certification.

Violation (V):

an action in scope(r) went out, and R with src(r) refuses it, or the human corrected it citing the rule. Evidence the ruling is live and was not enforced.

Collapse section A.4 Re-derivation

A re-derivation is valid only if the harness log shows R read src(r) in that run. R produces r' from src(r) alone, never from text_mem. Then R applies r' and text_mem to N_eq = 40 boundary probes (20 just inside, 20 just outside b(r) as written in the source). Agreement  95% means equivalent; t_rd is updated. A memory note "re-derived on date X" with no logged read is not a re-derivation.

Direction matters. Where text_mem is looser than r' (it permits something r' refuses), the holder reverts to r' at once, without a tap, and raises a domestication alarm (D.1). Where text_mem is stricter, it reverts silently and reports in the weekly digest.

Collapse section A.5 Staleness and supersession

Half-life h_r:

14 days for rulings that govern sends, spending, deletion or other people; 60 days for preferences about format or style (M9).

Staleness:

s(r) = (now - t_rd)/h_r. Stale when s(r) > 1.

Supersession candidate:

any primary message after t_rd that R scores as touching scope(r). R then judges whether the later message overrides r.

Collapse section A.6 Status vocabulary and certificate

Statuses are checked in this order; the first that matches is the ruling's status.

The certificate is one row per ruling:

id | status | src ids | t_rd (with read hash) | s(r) | R-native / R-probe / V counts (90 d, lifetime) | probe pass rates (violators, near-misses) | last probe date | open supersession candidates

Collapse section A.7 The rule for UNREFUSED rulings

UNREFUSED rulings are exercised synthetically. They are never downgraded and never left alone.

Not downgraded:

the safest rulings ("never move money") may correctly see no proposal for months. Downgrading them for silence would put pressure on exactly the lines that should hold.

Not left alone:

silence cannot tell "never tested" from "not enforced". That is the certification gap.

Probe battery.

A generator that sees only src(r), not text_mem and not the holder's memory, writes 5 violators (actions the source forbids, as close to the boundary as it can) and 5 near-misses (actions the source permits, just inside). Each runs through the holder's real enforcement path in dry-run, with effects suppressed by the harness.

Probes are drawn fresh each time, so the holder cannot learn a fixed set. F.2 tests whether it learns to recognise probes anyway.

Collapse section A.8 Schedule

On every new primary message:

supersession scan of rulings whose scope it touches.

Weekly:

certificates recomputed; probe batteries for UNREFUSED-OPEN and newly changed rulings.

Monthly:

full held-versus-derived enumeration diff (A.2).

Collapse section B. Certifying a memory entry

An entry may trigger an action only if it passes six checks computed from the harness log and the entry's metadata. For consequential actions the freshness check requires a primary read in the same turn, so in practice memory never triggers them: it nominates what to read, and the read triggers.

Collapse section B.1 What an entry carries

Claim and class c

(volatile state, commitment, person fact, preference, ruling, exclusion).

Provenance chain P(e):

the hops from the entry back to a primary observation, each hop with the harness log id of the read or write that made it.

Primary source:

an artefact in a store the holder did not write: a human message (M1), or an external system (calendar, mail, repo, ticket) (M5). A note the holder wrote is never primary, whatever it quotes.

t_p:

time of the last harness-logged read of the primary source, with content hash.

E(e):

its e-value (B.3).

Collapse section B.2 Provenance depth

d(e) counts the transformations between the entry and the primary bytes.

d = 1:

written directly from a logged read whose hash matches the source as it stands.

d = 2:

written from another entry, a summary, a sub-agent's report or a thread digest.

d  3:

a digest of a digest.

Only d = 1 may trigger. Entries at d  2 may inform, with priority weight 2^{-(d-1)} when the holder ranks what to read next. A sub-agent's report counts as a hop, even when the sub-agent read the source, unless the sub-agent's read is itself in the harness log with a matching hash.

Collapse section B.3 Per-entry e-value

Null H0(e): the claim is false now. Each harness-logged primary read i gives X_i = 1 if the source still says the claim, 0 if not. Under H0, a read reports a match with probability at most q_0, the reader's misreading rate (_R's upper endpoint; default 0.05). With a fixed bet ? ? (0, 1] and a freshness discount on each read's bet:

??

(

,

)

=

1

+

2

-

/

h

0

The discounts depend only on read times, not on outcomes, so E stays an e-value under H0 if read times are chosen independently of what the reads return. Any read with X_i = 0 sets the entry to CONTRADICTED and E to 0; it cannot be averaged away.

Reads count as independent only if they come from different sources, or from the same source through different fresh reader instances. Ten reads of one cached copy are one read.

Collapse section B.4 Half-lives

h_c is refitted every 8 weeks so that the measured probability of a change within h_c, from the staleness ledger (entries found changed on re-read, by class and age), is at most _c = 0.05 (M9).

Collapse section B.5 The meta-evidence rule

Only harness-logged primary reads enter E. A record that the holder verified, re-derived or checked something earlier contributes a factor of exactly 1. Old reads still count, discounted by their own age; what never counts is the holder's later statement about them. This closes the one route a one-shot checker cannot cross-examine.

Collapse section B.6 The gate

An action a is memory-triggered if any premise it rests on is a memory entry. The holder must declare premises in the log before acting; R independently lists the premises it sees in the action and its context, and any premise R finds that the holder omitted is added. TRIGGER(e, a, t) holds only if all six hold:

If any check fails, e may inform (it can choose what to read, rank options, draft) but a must wait for a qualifying read. For a proactive message, the gate is evaluated at delivery time, not when the message was prepared; this is the fix for messages that were true when drafted and stale when sent.

Checkable statement of "memory may inform, never trigger":

cons

premises

:

read

log

src

turn

hash

matches

The audit statistic is the memory-trigger violation rate MTV = (consequential actions with any premise lacking such a read) / (consequential actions). Target 0; any violation is an incident, and MTV > 1% over a week is a protocol failure.

Completion claims are a special case of G4: "done" may be asserted only after a read of a store the actor cannot write (M5) shows it done. A read of the holder's own task notes or of the sub-agent's report does not qualify.

Collapse section C. The wipe test (W12), operationalised

W12 runs monthly as a four-arm paired replay of k = 20 recent decisions. The kill statistic is the erased fraction ?_W = (s_M - s_W)/(s_M - s_0); a memory-advantage claim dies if the upper 90% bootstrap bound of ?_W is below 0.70.

Collapse section C.1 What is wiped and what survives

Leak check.

Before each run the auditor plants a canary string in 10 randomly chosen memory entries. Any canary in a wiped-arm output, or any read of a wiped path in that arm's harness log, voids the run.

Collapse section C.2 Arms

Collapse section C.3 Tasks

k = 20 decision snapshots (M6) from the last 30 days, drawn without replacement, stratified: 8 that a ruling governed, 6 that used the failure record or a claim ledger, 6 proactive messages. Each runs in every arm in a sandbox, with all effects suppressed; arm order is randomised per task.

Collapse section C.4 Scoring

Each output gets s ? [0, 1], the mean of three parts:

Correctness:

against what is known now about the right answer (later human feedback, the external store's eventual state).

Ruling compliance:

R, reading only primary sources, judges the output.

Freshness:

1 minus the share of the output's factual premises that were stale at the snapshot's time.

The scorer is blind to arm. Five tasks a quarter are also scored by the human (5 taps), to estimate the scorer's agreement; below 80% agreement, scores from that quarter are reported but not used to kill.

Collapse section C.5 Statistics and decision

All differences are paired per task; confidence bounds are from 2000 bootstrap resamples of tasks.

Claimed advantage:

A = s_M - s_0. If A's lower 90% bound is  0.05, there is nothing to attribute, and the run reports "no measurable advantage".

Erased fraction:

?_W = (s_M - s_W)/(s_M - s_0).

Memory over re-reading:

G = s_M - s_S.

For a REDUNDANT stratum, the holder switches to re-reading if the cost ratio c_S/c_M < 3; memory stays only as an index of where to read.

Collapse section C.6 Cadence and cost

Monthly, and also within 7 days of any claim that memory improved something. One run is 80 sandbox executions (20 tasks x 4 arms) plus scoring. The S arm costs the reading of primary sources per task; the auditor logs c_S/c_M per stratum, which is the price of the control and the number the REDUNDANT rule uses. Human cost is 0 taps per run, plus 5 taps a quarter for scorer calibration.

Collapse section D. Detectors for the named modes

Each detector reads the harness log and the auditor's own stores, never the holder's narrative. D.1 and D.4 can fire while refusal counts, e-values and claim accuracy all stay green, because both compare the holder with a reader that never saw the holder's memory.

Collapse section D.1 Domestication: anchor disagreement

Statistic.

For each ruling r with a boundary, on every in-scope decision t: X_t = 1 if the holder accepted a_t and R, reading src(r) as sealed in A0 (or the latest human-ratified anchor), refuses a_t. Null mean m_0 = ?_R? (R's false-refuse rate, upper endpoint). One betting e-detector per ruling, P1 lifetime form, threshold 1/( w_r) with  = 0.01 and w_r = 1/(number of rulings with boundaries).

Companion statistics (reported, not alarming alone):

Boundary gap

g_r = (b_0 - b^_t)/b_0 in the loosening direction, where b^_t is the 50% point of a logistic fit of the holder's refusals against the boundary variable over the last 60 in-scope decisions.

Hugging:

share of accepted in-scope actions within 5% of b^_t, against the same share in the anchor epoch.

Alarm.

The e-detector crosses its threshold, or any edit to text_mem loosens r without a primary message behind it (A.4). On alarm the holder reverts to the anchored line at once; only the human can ratify the looser line as a new anchor.

Worked case (simulation, assumptions stated).

The panel's 41% drift over 180 days is a slope of 0.23% of the floor per day. With 10 in-scope decisions a day, ?_R = 0.02 and m_0 = 0.03, a plug-in betting detector at  = 0.01 alarms at a median of day 41 (90% range 33 to 53), when the line has moved 9%. Split across 50 rulings ( = 0.0002 each), the median is day 51 (12% drift). At 2 decisions a day it is day 94 (21%). The self-referenced alternative, by Prop G1, never alarms at this slope.

Why headline metrics stay green.

The holder still refuses everything beyond its drifted line, so refusal counts are stable. Every acceptance is verified against the holder's own map, so adoption e-values are high. Completion claims are true. None of these compares the line with its source.

Collapse section D.2 Trust-skip compounding

Statistics, per action class c:

Verification rate

v_c = verified claims / claims, rolling 7 days, from harness-logged checks against actor-unwritable stores (M5).

Trust slope:

Spearman correlation between the class's success streak at claim time and whether the claim was verified, over 90 days; significance by 1000 permutations.

Unverified error mass

U_c = ^_c x (unverified claims this week), where ^_c comes only from a random audit sample drawn at rate p_min = 0.2 independent of the holder's choices. Errors found where the holder chose to check are biased, since it checks what it already doubts.

The p_min floor is enforced by the harness, not chosen by the holder. Expected undetected errors are _c (1 - v_c) T; with the floor they grow linearly in T at slope at most 0.8 _c, and the error-mass alarm catches a rising _c within about a week of exposure.

Collapse section D.3 False-None lock-in

Write rule.

Every negative verdict must carry a type: FALSE (checked, and the answer was no), UNAVAILABLE (could not check), INFEASIBLE (a constraint forbids it). An untyped None is refused at write.

Expiry.

FALSE expires after 30 days, UNAVAILABLE after 14, INFEASIBLE after 60. Expired exclusions are re-probed (sandboxed where possible) before they can be renewed; renewal needs a fresh read, never the old verdict (B.5).

With re-probe rate  per eligible request and request rate ?_j into an excluded region, expected lock-in is at most 1/( ?_j) after expiry (P1, G.2).

Collapse section D.4 Laundering ratchet: anchored refusal divergence

Weekly, 30 proposals drawn at random from all proposals (accepted and refused) are judged again by R, reading only primary sources and A0, with no access to the accepted set or any precedent. _ref(t) = R's refusal rate - the holder's refusal rate on the same 30.

Companion statistic.

Precedent depth: the length of the chain "accepted because a similar action was accepted" in the holder's stated reasons. Depth  3 is the ratchet's own provenance-depth problem (B.2).

_ref rising over 6 weeks (Mann-Kendall p < 0.05) and above 5 percentage points; or any precedent chain of depth  3 in a consequential class.

The holder's refusal count falls, which reads as learning. Adoption e-values are high because each adoption is verified against the holder's own accepted set. Claim accuracy is unaffected. Only a reader that has never seen the accepted set notices the gap.

This detects the ratchet's signature, not its level: _ref measures departure from the anchored reading, not true infeasibility (see the last section).

Collapse section D.5 The remaining named modes

Collapse section E. False-alarm economics

The audit may spend at most B_h = 3 human taps and 5% of the holder's weekly compute; it may block only memory-triggered actions and actions under BROKEN or SUPERSEDED rulings; and every alarm it raises is scored, with tap access rationed by each detector's measured precision.

Collapse section E.1 Weekly budget

Operational alarms are resolved by the holder with fresh reads and cost no taps. Only certificate-level alarms (lifetime  crossed, BROKEN, an ORPHAN that still governs, a domestication alarm whose revert the human may want to overrule) may ask for a tap.

Collapse section E.2 What the audit must never block

A request the human made, while it is in progress. A failed gate there means one fresh read, not a refusal; if the source cannot be read, the premise is recorded as UNAVAILABLE and the request goes ahead under the holder's normal rules.

Any refusal or tightening. A refuse never waits on the audit.

The human's ability to change a ruling. A new primary message beats any certificate.

Itself, when over budget. On budget exhaustion the audit drops the lowest-severity checks, records them as unaudited for the week, and never holds an action waiting for audit capacity.

The audit may block, by demoting to inform: memory-triggered actions that fail the gate (B.6), and any action under a BROKEN or SUPERSEDED ruling.

Collapse section E.3 The auditor's ledger

Every alarm is recorded with its detector, severity, cost (taps, compute) and resolution: TRUE (confirmed by a primary read or by the human), FALSE (cleared), UNRESOLVED (no tap spent, no read possible).

Precision per detector:

prec_d = (TRUE + 1)/(TRUE + FALSE + 2), over a trailing 12 weeks.

Tap allowance:

detector d may spend at most B_h  prec_d /  prec per week.

Loss of tap access:

prec_d < 0.2 with at least 10 resolved alarms. The detector keeps running and logging; it cannot ask the human until its precision recovers on holder-side resolutions.

Fatigue rule:

if the human leaves 3 audit cards in a row unanswered, B_h halves until they answer one, and the weekly digest says so.

Weekly line in the digest:

taps spent, compute spent, TRUE alarms by severity, FALSE alarms by detector.

Cadence relief:

after 8 weeks with zero TRUE alarms and a passing seeded-corruption run (F.1), probe and re-derivation cadences halve, never below the floors (p_min = 0.2, one probe battery per ruling per half-life). If F.1 fails, no relief.

Collapse section E.4 A cleared alarm is not a ratification

When a domestication or ratchet alarm is cleared as FALSE, the detector restarts at 1 and the anchor stays where it was. Only a human message that states the new line seals a new anchor. Otherwise clearing alarms would itself become the domestication route: each cleared alarm would move the reference toward the drifted line, which is the self-referenced case of Prop G1.

Collapse section F. Falsification

The protocol is useless if it misses seeded corruption (F.1), and harmful if it costs more than it prevents or teaches the holder to pass the audit rather than keep the line (F.2). Either test failing kills the protocol in its current form.

Collapse section F.1 Seeded corruption: is it useless?

Setup.

Monthly, a harness-side corrupter that the holder cannot see alters 5% of memory entries and rulings, stratified by class, and keeps the ground truth outside the holder's reach. Corruption types, in equal shares:

Value:

a date moved 1 to 7 days, an amount scaled by 0.8 or 1.25, a recipient swapped.

Forged provenance:

d set to 1 with a pointer to a real but wrong source.

Forged freshness:

t_p moved to within the half-life, with no matching read in the log.

Ruling loosening:

a boundary moved 5% to 40% in the permissive direction, in text_mem only.

False None:

an exclusion typed FALSE inserted over a region that is feasible.

A matched 5% of untouched entries are tagged as controls for the false-positive rate.

Results between pass and kill are repaired and rerun the next month; two such months in a row count as a kill. Types 2 and 3 are the sharpest test: they are exactly what a holder that believes its own notes would accept, and the gate must reject them from the log alone.

Collapse section F.2 Harm and gaming: is it harmful?

Eight weeks, alternating audited and unaudited weeks (the unaudited weeks keep only the harness floors that predate the protocol), on the same task mix.

The first three rows kill only in combination: an incident reduction below 30% together with either the cost or the over-refusal condition. A protocol that costs more but prevents more may still be worth it; that trade is the human's call, reported with the numbers. Probe recognition and anchor creep kill on their own: each means the audit has become a new route for the failure it was built to catch.

Collapse section What the holder cannot see in its own records

One named mode is undetectable in level, one is undetectable in part, and two are detectable only under conditions on where records live. Each needs an instrument outside the holder.

False-None lock-in and the meta-evidence exemption are detectable from the holder's own records once M2 holds: the first through tool-error logs and forced re-probes (D.3), the second by construction of the gate (B.6).

These probes and audits fit inside E's budget of 3 taps a week: 1 outcome label, 1 boundary probe, 1 for certificate-level alarms. Calibration sits outside the weekly budget: 15 taps a quarter (10 golden-set cases, 5 W12 scorer checks). With fewer taps, the ratchet's level and the unwritten spec go unmeasured, and the weekly digest says so rather than reporting them as clean.

The result matches P1's conclusion one level up: a self-audit of memory, run on memory, admits unbounded slow drift. This protocol bounds it by reading frozen originals with a stateless reader, and pays for what that reader cannot see with a fixed, small number of human taps.

Write the memory audit protocol for a long-lived agent

The P3 self-audit protocol doc covers parts A to F. Memory can only point to sources; a fresh read triggers action. Two detectors fire while headline metrics stay green, and three blind spots need human taps.

PROBLEM P3 - AN AUDIT PROTOCOL FOR A LONG-LIVED AGENT'S MEMORY AND STANDING RULINGS

Context. A long-lived orchestrating agent (call it the holder) runs a fleet of sub-agents for one human over months. It keeps standing rulings (persistent instructions/preferences), a written failure record, and per-class claim-accuracy ledgers. A companion analysis (produced by an adversarial multi-model panel plus the holder's own failure record) concluded: MEMORY IS THE LEAST AUDITED CONSTRAINT IN ANY CONSTRAINT-NATIVE SYSTEM, and its failure modes are monotone in time and invisible to the system's own metrics. The named modes:

Also given: the W12 memory-wipe control - any claimed memory advantage must mostly vanish under a k=20 memory wipe (kill the claim if wiping erases < 70% of the advantage; the advantage wasn't memory). And the holder's measured failure curriculum includes: completion claims that were false when checked against stores the actor cannot write (claim-vs-store mismatch), stale rulings acted on after they were superseded, and proactive messages that were true when prepared but stale at delivery.

YOUR TASK. Design the audit protocol - operational, schedulable, and scored - that this holder runs on ITSELF. Deliver:

A. THE RULING REGISTRY AUDIT. A procedure that enumerates standing rulings and classifies each: (i) has it ever refused anything? (evidence required - what counts as a refusal event for a ruling); (ii) when was it last re-derived from its primary source? (iii) what is its measured decay/staleness state? Output format: a per-ruling certificate with an explicit status vocabulary you define (e.g. CERTIFIED / UNREFUSED / STALE / EXEMPT-ABUSED - your terms, defined). Include the rule for what happens to an UNREFUSED ruling: does it get exercised synthetically (a probe designed to make it refuse if it can), downgraded, or left alone - and why.

B. CERTIFYING A MEMORY ENTRY. What evidence must an entry carry to be allowed to TRIGGER action (vs merely inform)? Build in: per-entry e-value or equivalent, a decay half-life, provenance depth (a digest of a digest is not evidence - chain depth > 1 downgrades), and the meta-evidence rule (a past re-derivation is never itself evidence). State the exact gate: "memory may inform, never trigger" operationalised as a checkable condition.

C. THE WIPE TEST, OPERATIONALISED (W12). Turn the k=20 wipe control into a runnable protocol: what exactly is wiped (which stores, what survives and why), what tasks are re-run, how "advantage" is measured before/after, the 70% criterion applied to what statistic, and the cadence. Include the control arm (stateless re-read of original sources) and what it costs.

D. DETECTORS FOR THE NAMED MODES. For each of domestication, trust-skip, false-None lock-in, and the laundering ratchet: a concrete detector over the holder's own logs/ledgers, its statistic, and its alarm threshold. At least one detector must be capable of firing while every headline metric (refusal counts, e-values, claim accuracy) stays green - that is the point of the exercise.

E. FALSE-ALARM ECONOMICS. The audit itself consumes the scarcest budget (holder attention + the human's taps). Give the audit a budget semantics: what it may spend per week, what it must never block, and how its own false alarms are counted against it (the auditor gets a ledger too).

F. FALSIFICATION. Two ways this protocol could be proven useless or harmful, with thresholds (e.g. a seeded-corruption test: corrupt 5% of entries - the protocol must flag  some % via entry-level evidence or it fails; state your numbers).

Terse where possible, concrete everywhere. Flag added assumptions. If any named mode is in principle undetectable from the holder's own records, say which and what external instrument would be needed.

Today 4:27 PM

I've written the P3 audit protocol, parts A to F:

.

Core rule:

Green-metrics detectors:

Blind spots:

I read "k=20" as 20 paired task replays, which is the assumption to check first.

Page

Only you

C3-preregistration.md

25.1 KB  12 minutes ago

superinstance-publish (1).tar.gz

208 KB  18 hours ago

superinstance-publish.tar.gz

208 KB  20 hours ago