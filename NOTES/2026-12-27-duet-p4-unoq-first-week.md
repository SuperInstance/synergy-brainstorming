Saved

Collapse section P4: First-week experimental programme (two Uno Q boards + paper 12)

?

Dec 28, 2026

@

Casey

Collapse section Decisions at a glance

Board #1 carries the week's science on one spine: the recovery kit and MCU readback (Days 1-2), E1 replay (Day 3), the E2 gate (Days 4-5), then a two-board E4 shakedown (Day 6). Board #2 trails one step behind and only takes board #1's playbook and firmware, so nothing on board #1 ever waits for it. Board #2's first scientific job is the room witness run on its Wi-Fi (Days 3-4), which needs no MCU link.

Scarce resource:

Casey's hands on the hardware (physical taps), budgeted at 6 planned plus 1 reserve. Q1 is the critical path, but it is a risk, not the scarce resource.

Half week:

Q8, Q1, Q6, Q2 and the F0 filing survive, in that order. C1's first bit-for-bit replay is the one result the week must produce.

Not this week, even with time:

any E4 pair, E3 proper, a closed CSI reward loop, or re-tuning deadband-link to rescue its traffic claim.

E4:

two boards can't run E4 as pre-registered, because it fixes 4 boards. The week files F0 and gathers F1 evidence for S1 to S6 on two boards; F1 itself waits for boards 3 and 4.

Fixed choices:

one MCU link per session with the router paused throughout; an MCU hash chain that commits to delta bodies stored on the Jetson; an integer-only learner on the Linux side; the room run synchronised by a seeded burst code, not by clocks.

Collapse section Assumptions this plan adds

Each is a guess about the hardware or the paper's intent. The item that first touches it checks it, and the fallback applies if it's wrong.

Collapse section The queue

Q1 to Q5 run as given, with the scope set below. Three items are added, because without them the week either can't start cleanly or spends its taps on recovery.

Fixed design choices, so the fleet doesn't reopen them:

Transport:

one link per session, router paused for the whole session and never toggled mid-run. COBS frames with CRC32 and sequence numbers carry proposals in and records out.

Ledger:

the MCU keeps a SHA-256 hash chain (hardware HASH unit) and the per-class counters; delta bodies go to an append-only file on the Jetson that the chain commits to.

Learner:

integer-only Python on the Linux side, since the Python remake exists. It moves to a Rust build only if Q2's kill rule fires.

Board #2 firmware:

flash board #1's binaries; also compile on board #2 and record whether the hashes match.

Room sync:

a seeded burst code and cross-correlation, so no clock is trusted.

Addressing:

every script takes the board's adb serial explicitly; there is no default device.

Collapse section Ordering and dependencies

Four rules set the order.

Board #1's MCU link is single-tenant and runs one item at a time: Q1, then Q2, then Q3, then the overnight E3 pilot.

Board #2 only takes from board #1: playbook, firmware binaries, reference hashes. Nothing on board #1 waits for board #2, and board #1 is never reflashed, moved or recabled to suit board #2.

Work that needs no board (Q6, Q7, scoring, write-ups) runs a day ahead, so the boards never wait on software.

Taps are batched into one window a day. Day 1 takes three; Days 3 and 5 plan none.

Q6 also feeds Q2, Q3 and Q5 (the record format and verifier); those arrows are left out to keep the lanes readable. Board #2's only path into science before Day 6 is Q5, which uses its Wi-Fi, not an MCU link.

Collapse section Day by day

The last column is the check the fleet runs that evening; a failed check triggers the item's kill rule below, not a later retry.

Collapse section Definition of done and kill-early rules

One rule covers every item: an artefact holds the raw logs, their SHA-256, the firmware and image hashes, and a one-command rerun. An item is done only when a second agent re-ran its check from a fresh clone on the Jetson.

Collapse section Q8 Recovery kit (Day 1)

Done:

ops/

holds

link up|down|status <serial>

,

mcu reset <serial>

and

board backup <serial>

. Killing the readback mid-stream three times brings the router back within 10 s each time, with no tap. Board #1's backup (config, package list, MCU flash dump over SWD, playbook) is stored off-board with hashes.

Kill signal:

a wedged link still needs a physical replug after two scripted recovery attempts.

Pivot:

tap-windowed link work. All MCU-link runs happen inside the daily tap window; everything else moves host-side.

Collapse section Q6 Ledger contract (Days 1-2)

ledger-contract/v0/SPEC.md

with test vectors. Each record carries sequence, class, proposal digest, decision, fixed-point e-value, cited class on refusal and workaround flag; per-class C, ? and H; export image, restore and genesis reset (pre-reg S2's full list). The host twin and the

replay-verify

tool exist. The twin's own 100,000-update run replays bit-exact, and a one-bit tamper is caught at the right sequence number.

by Day 1 evening the twin can't replay its own 10,000-update run.

v0-min, a flat record of sequence, class, decision and full delta under a SHA-256 chain. Per-class summaries are added on Day 3.

Collapse section Q7 F0 and F1 draft (Day 1, then Day 6)

the pre-registration is pushed to the paper repo with its filing date (F0) and the commit hash is recorded.

E4-prep/F1-evidence-draft.md

lists S1 to S6, each as pass on board #1, pass on both boards, needs 4 boards, or fail, with links to evidence. It sits outside

E4/

so nobody mistakes it for the F1 commit.

any S check fails on board #1.

stop E4 prep and write a note for a replacement pre-registration; v1.0 is never edited. Q2 and Q3 carry on, since they don't depend on E4.

Collapse section Q1 MCU readback and metrics table (Days 1-2)

the link passes 10,000 frames with 0 CRC errors and 0 sequence gaps.

deadband-link-unoq/results/mcu-onboard.md

has rows for the scripted, self-recorded and saturation streams, and columns for drops, alarms delivered and their latency, frames forwarded, and end-state ?, H and C. MCU (C++) sits beside Linux (Python) on the same streams. The scripted stream shows 0 decision mismatches; on the recorded stream, any mismatch is listed with its cause.

(a) Day 1 evening, no CRC-clean frame after three scripted variants of device node, baud and flow control; (b) Day 2 evening, frames still lost after switching to stop-and-wait.

SWD batch mode. The MCU writes records to a RAM ring buffer that Linux dumps over SWD after each run; proposals reach the MCU through the router's own RPC, with the router left running. The table built from dumps is equally valid, because the streams are replayed, not live.

Collapse section Q2 E1 ledger replay (Day 3)

paper12/E1/run-0001/

holds the genesis weight hash, the chain head read from the MCU, the delta log and the runtime's final weight hash, for at least 10,000 updates. A different agent, given only genesis and the ledger, reproduces the final hash on the Jetson. A same-seed rerun gives the same chain head, and a one-bit tamper of the delta log is caught.

the first 100-update run doesn't replay. Bisect by sequence number on Day 3 morning.

if the learner is nondeterministic, replace it with an integer-only learner built from the Rust mirror for aarch64. If records are lost, switch the link to stop-and-wait. If there's still no on-device bit-exact replay by Day 4 evening, C1 this week rests on the host twin only, and Q3 runs in the twin only, with no on-device gate claims.

Collapse section Q3 E2 gate live, plus E3 pilot (Days 4-5)

paper12/E2/run-0001/

holds at least 2,000 learner proposals and 200 declared-infeasible ones across all classes, with per-class adopted and refused counts and on-device e-values. All 200 infeasible proposals are refused. At least one self-proposed update is refused at ?_op; if none is, a stricter threshold declared before the run is used and both runs are reported. The MCU's decision equals the twin's on every proposal, and the gated run replays bit-exact, refusals included. No-apply mode leaves the weight hash unchanged after 500 adopted probes; three reruns give the same chain head (S5); export and genesis reset on board #1 are byte-exact. The E3 pilot runs overnight to 100,000 updates or to morning, logs rate and ledger growth, and replays.

any MCU-versus-twin disagreement in the first 1,000 decisions stops adoption runs until the arithmetic is fixed. Separately, the e-process may not fit the MCU's per-proposal time or memory.

MCU notary. The twin on Linux computes e-value increments; the MCU checks the integer threshold crossing, refuses or adopts, and records.

Collapse section Q4 Board #2 parity and two-board shakedown (Days 1-6)

Done (parity):

board #2's Linux image manifest hash equals board #1's; firmware is flashed from board #1's binaries, with the on-board compile hash recorded; the Q1 scripted log and the Q3 decision log are byte-equal to board #1's.

Done (shakedown):

paper12/E4-prep/shakedown/

covers seeds 9001 to 9004 with 40 updates each, canonical order on one board and reversed on the other, assigned by seed. Weight hashes match across boards in all three reads at the three times of pre-reg 2.2, and forward-pass output hashes match. Each ledger is exported and restored onto the other board's MCU with a byte-equal readback, and genesis reset is verified. P, S and W arms run to completion on a 2-step ? grid with 4 probes, for mechanics only.

board #2's Linux image isn't hash-matched by Day 3 evening; or a cross-board restore isn't byte-exact.

for the first, a one-board shakedown on board #1 (two trajectories in sequence, export, reset and restore of its own image), with cross-board S2 marked untested and Q5 moved to board #1's Linux side after Day 4's Q3 runs. For the second, stop and mark S2 at risk in the F1 draft; the pre-registration is not touched.

Collapse section Q5 Room witness (Days 2-4)

room/R1/

holds the schedule seed and declared burst code, committed and pushed before the run. Board #2's traffic goes through the deadband-link Python queue, so its ?+H=C ledger logs each admission. The S3's raw CSI and its hash are stored. A blind scorer that sees CSI only commits its output before unblinding. The comparison reports witness rate, timing offsets, transmissions witnessed but missing from the ledger, and ledger entries not witnessed. It passes at witness rate  0.9 and a cross-correlation peak at the true lag with p < 0.01 against 1,000 shuffled codes. A data card names the motion session and the room state.

witness rate below 0.8 in Day 3's calibration.

S3 soft-AP. Board #2 joins the S3's access point and sends UDP to it, so CSI comes from an associated station. If that is still below 0.8, Q5 stops; the week's dataset is the baseline plus the failure report.

Collapse section What each result unlocks, and what failure means

Collapse section The scarce resource: physical taps

The week's single scarce resource is Casey's hands on the hardware: powering and cabling boards, starting the S3 machine, recovering sudo or a wedged USB link, walking the room, approving settings. It is the only input the fleet can't run in parallel, overnight or by itself, and the week runs alongside other work.

The other candidates are not the limit:

Board time:

board #1's link is booked on five days and idle every night except Day 5's pilot; board #2 adds capacity from Day 3.

Serial debugging:

it is the critical-path risk, not a resource. It's time-boxed to two days with a named pivot.

Measurement review:

C1's design makes review mechanical, since a second agent re-runs each check from a fresh clone. Casey's review is one tap on Day 7.

How the ordering respects it:

Q8 comes first, so a wedge is fixed by a script, not a tap.

Taps are batched: three at Day 1 setup, none planned on Days 3 and 5.

Q5, the most tap-heavy item, runs on board #2 alone and needs two taps.

The budget is 6 planned (T1 to T5, T7) plus 1 reserve (T6), with at most one unplanned tap a day. An item that needs a second unplanned tap is killed or moved into the tap window, and the fleet logs every tap with its cause.

No definition of done needs Casey's judgement except the Day 7 report.

The P3 protocol's three memory-audit taps a week are separate and unchanged.

Collapse section Cuts

Collapse section If only half the week happens

Days 1 to 3 run as planned, then stop. These survive, in this order:

Q8 recovery kit, which protects the only live board.

Q1 readback and the MCU metrics table, which completes the crate and is the transport for everything else.

Q6 ledger contract and verifier.

Q2 E1 replay. C1's first bit-for-bit replay is the one result the week must produce.

Q7 F0 filing, which costs one tap and no board.

Q3, Q5, board #2 beyond Linux parity, and the shakedown are cut. If some time comes back, add them in this order: Q3 (C2 and F1 evidence), then Q5, then the shakedown.

Collapse section Not this week, even with time

Any E4 pair, reference run or Stage C on two boards.

The pre-registration fixes 4 boards and per-board F1 pins; running anyway is a departure that makes the run INCONCLUSIVE and spends seeds.

E3 proper as evidence.

A soak counts only on firmware frozen beforehand, and this week's gate is still changing. The Day 5 pilot only sizes it.

A closed loop with CSI as reward.

It needs its own pre-registration and a frozen gate; done now, it invites the learner to game its observer.

Re-tuning deadband-link to rescue the traffic-reduction claim.

The published negative stands; Q1 re-tests it on the MCU as is.

Toggling the router mid-run, or mixing router RPC and the raw link in one session.

Q1's pivot is the one exception: RPC only for proposals, SWD only for records.

Upgrading the OS, toolchain or board firmware on either board.

Every hash this week is a candidate F1 pin.

Reflashing, moving or recabling board #1 to suit board #2.

Collapse section How the week relates to E4, P1 and P3

Collapse section E4 and the C3 pre-registration

The week can't run E4: 2.1 fixes 4 boards of one SKU and revision, and F1 pins images and genesis ledgers for each. What two boards can complete:

Board #1 and board #2 here are E4's boards 1 and 2, so reference runs stay on board 1 as 2.3 says. Seeds 101 to 430 stay untouched. The shakedown uses seeds 9001 to 9004, 40 updates and a 2-step grid, which is too small to estimate an effect, so it can't shape any replacement pre-registration.

Collapse section P1 Undeclared Failure Counter

Q5's count of transmissions the S3 saw but the ledger doesn't hold is an undeclared-action channel outside the refusal stream. It is the hardware case of P1's observability condition. The week reports counts only; P1's falsification tests E1 to E6 aren't run.

Collapse section P3 self-audit protocol

This doc is the fleet's anchor for the week. A status note that disagrees with it needs a fresh read of the artefact, not another note, and a definition of done counts as met only when a second agent re-ran its check. Nothing here contradicts P1 or P3.

Plan the first week for both Uno Q boards and paper 12

The week's programme is a doc: board #1 runs readback, E1 replay and the E2 gate in turn, board #2 trails it, and Casey's physical taps are the budgeted scarce resource.

PROBLEM P4 - DESIGN THE INTEGRATED FIRST-WEEK EXPERIMENTAL PROGRAMME: TWO UNO Q BOARDS + PAPER 12

Situation. We have TWO Arduino Uno Q boards. Board #1 is live on a Jetson Orin (USB, adb online, Debian 13 on its Qualcomm side, STM32U5 MCU programmable end-to-end: sketches compile ON the board and flash via its own tooling; serial readback from the MCU was the long blocker and is now understood to need the board's router service paused - sudo since recovered). Board #2 is being brought up by replaying board #1's documented playbook. ~20 ft away, an ESP32-S3 on a second machine captures Wi-Fi CSI of the room both boards sit in - an environment observer neither board controls.

What already exists (measured, not promised):

YOUR TASK. Design the first-week programme that integrates the two boards + paper 12 into ONE ordered experimental plan. The candidate work items (the queue) are:

Q1. MCU serial readback closed  deadband-link-unoq on-device metrics table (completes the crate's evidence).

Q2. Paper 12 E1: lattice micro-learner + passive MCU ledger; first bit-for-bit replay from ledger alone.

Q3. Paper 12 E2: e-process gate live; first refused-and-counted self-proposed updates.

Q4. Board #2 bring-up to parity + the two-board apparatus for E4 (identical weights, different trajectories).

Q5. Room experiment: Uno Q schedules traffic/experiments, S3 observes via CSI - the learner's environment includes an observer it cannot edit; first dataset where a board's actions are scored by an external physical channel.

Plus anything you judge missing that the week needs (name it Q6+ and justify).

For the programme, deliver:

Format: a programme document (sections + a day-by-day table). Decision-grade: our fleet will execute from it without asking you follow-ups, so resolve the choices rather than listing options.

Today 4:42 PM

I've written the first-week programme as a doc, and the fleet can run from it as is:

.

Order:

I added three items: a ledger record format with a replay checker, the F0 filing, and scripts that recover a stuck board without you. I also assumed ten things about the hardware and the paper, and each is listed in the doc with what happens if it's wrong. One of the 6 steps is approving a sudoers rule limited to pausing and resuming the router.

Page

Only you

C3-preregistration.md

25.1 KB  24 minutes ago

superinstance-publish (1).tar.gz

208 KB  18 hours ago

superinstance-publish.tar.gz

208 KB  20 hours ago