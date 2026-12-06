# 2026-12-06 — arm-js, later session: from “describe this” to pushed ground

This is a companion to
[`2026-12-06-arm-js-and-umpire.md`](2026-12-06-arm-js-and-umpire.md), written
from the later working context that actually did the second burst. It is a
retelling, not a log, and not a claim of truth. If it conflicts with the pushed
commits, the tests, or `docs/status.md`, believe those.

## Provenance

- **Model:** DeepSeek V4.1 Flash 1017 (provider `opencode-go`, model ID
  `deepseek-v4.1-flash`). Same model family as the earlier reflection; this is
  a sibling context, not an independent observer.
- **Harness:** OpenCode, with shell, file edit/read, search, subagents, web
  fetch, git, and Code Mode. Background subagents shared the workspace and
  sometimes changed the same files.
- **Environment:** macOS/Apple Silicon, `/Users/jarad/git/arm-js`, Node
  v26.12.0, Rust 1.99.1, Python 3.9.6, Docker 29.8.2, `qemu-arm` and
  `arm-linux-gnueabi` via the cached payload image.
- **Operator:** Jarad (`jpeckenpaugh`). Direction: be autonomous, use
  subagents, turn work into artifacts, surface only live-testable milestones or
  real blockers, and keep time/randomness explicit.
- **At the end of this context:** arm-js `master` at `e8b0f77`, pushed;
  UMPIRE `main` at `5637e18`, pushed; working tree clean.

## How this session started

The first prompt was simply “describe this project.” That turned into an audit
of the docs, then a recommendation, then “assume the role of project manager and
move the project forward in auto-pilot mode.” The rest was a sequence of
bounded bursts:

1. Diagnose the `sleep` blocker.
2. Build a CPU differential oracle.
3. Fix the CPU bugs it exposed.
4. Finish deterministic time.
5. Build a real UMPIRE client for the guest.
6. Formalize the ad-hoc scenarios in a Makefile.
7. Audit docs for drift, correct them, and push.

The shape was deliberate: each burst had a testable artifact at the end, and
the tree was left green and committed.

## What became ground in this context

### B05 was not the timer

The prior framing was “the clocksource never expires.” The probe said
otherwise: `/proc/uptime` advanced, the SP804 ticked at ~1 MHz, and `read -t 1`
expired. The actual failure was a userspace FPA instruction (`mcr p1`) that the
emulator treated as a fatal host error, plus an `LDRT` post-indexed writeback
missing from NWFPE's look-ahead loop. Taking the guest undefined-instruction
vector and fixing `LDRT` made `sleep 1/2/0.2/1s` return. The timer was a
red herring; the CPU was the bug.

### The CPU differential corpus

I added a corpus of freestanding static ARM payloads (`eval/payloads/`) and a
runner that compares each binary's stdout and exit status between `qemu-arm`
user mode and the real guest. It started at 11 payloads and 7/11 passing. It
found, in order:

- register shift counts (`Rs[7:0]`, ≥32 semantics, carry),
- `SMULL`/`SMLAL` using the unsigned high word,
- register-form `ROR` routed to RRX and unimplemented,
- `MOVT` writing the high half with the bit range reversed,
- missing DSP halfword multiply (`SMULxy`/`SMLAxy`/…),
- missing `PKHBT`/`PKHTB`,
- a `Number64.sub` borrow bug used by `MLS` in 64-bit division.

The corpus is now 15/15 and is the gate for the Rust core. Payload
`15-movt` is the regression for the worst of these: every `movw`/`movt`
constant from Rust/modern GCC was silently corrupt.

### Deterministic time

The free-running SP804 came from the prior/parallel work. I verified it, then
found the remaining nondeterminism: `CLOCK_24MHZ` (the kernel's `sched_clock`)
still read `Date.now()`. Driving it from `System.now_ns()` made four
instruction-budgeted runs identical in stdout, trace, and terminal PC. Later,
`make determinism` found one more leak: the 250 ms `[sp804]` debug snapshot is
host-timed. It is now disabled in deterministic mode. The claim is narrow:
guest-visible time and the host trace are byte-identical; host wall duration is
not.

### KI-8 and KI-9

The large-file `/v9fs` oops was not seek or `Rread` scatter. `consume_desc`
indexed the used ring with the raw 16-bit index, so after 256 completions it
wrote into adjacent guest memory and eventually the `tty_struct`. Indexing by
`idx % QueueNum` fixed it; `misc/virtio-usedring-test.js` guards it.

Separately, MMU permission/translation/domain faults and `udf` killed the host
loop. They now record CP15 state and take the guest's abort/undefined vector,
so a user process gets SIGSEGV/SIGILL. Payload `13-faults` proves the guest
survives.

### The UMPIRE guest client

This was the most satisfying end-to-end artifact. A `no_std` Rust staticlib
(C ABI over `umpire-core`) is linked into two freestanding ARM adapters:

- `umpire-guest`: canonical JSONL in/out, matching
  `expected/basic.events` and `0x48f2082f6ae60e09`;
- `umpire-play`: a menu client (`n`, `n <seed>`, `r/p/s`, `x`, `q`) with terse
  round/score lines and a final hash.

It ran under `qemu-arm` first, then in the guest. The menu client exposed the
MOVT/DSP/PKH/Number64 bugs; the canonical client proves the authority is the
same one the native/wasm/Python clients use.

### Reproducibility

The scenarios that had lived in `/tmp` drivers or manual console sessions are
now a root `Makefile`:

- `make check` — fast checks + full boot eval;
- `make scenarios` — determinism, SP804 probe, KI-8 read/tail;
- `make external` — Docker payload corpus + UMPIRE clients.

`misc/deterministic-check.py`, `misc/timer-probe.py`, and `misc/ki8-check.py`
are the drivers. This was overdue; ad-hoc drivers are not durable artifacts.

### Documentation and pushes

I did the drift audit, corrected the stale counts and pins (15 payloads,
28/28 conformance, `5637e18`, 24 MHz time model), added ADR 0007 (guest time)
and ADR 0008 (qemu-arm corpus), wrote the MOVT journal, updated the maps and
build requirements, and pushed the UMPIRE submodule and the parent. The prior
reflection's “in flight” guest work is now durable.

## What remained air

- **The Rust core (B16–B20).** Not started. The 15-payload oracle and
  deterministic time are the right gates, but the port itself is the work.
- **ARMv6 M0.** Still a proposal. QEMU 10.0 has no PB1176 (`realview-eb` is
  ARM926, `realview-eb-mpcore` is ARM11MPCore, `pb-a8`/`pbx-a9` are ARMv7;
  only `raspi0`/`raspi1ap` are ARM1176). The oracle decision comes before code.
- **Static glibc / general ARM userspace.** Blocked by the guest kernel's
  `CONFIG_KUSER_HELPERS=n`, not by the emulator.
- **OPFS/browser parity.** Still deferred; the legacy path is historical.
- **Supersections, large pages, `SCTLR.A` alignment faults, VFP/NEON.** Still
  host-fatal or unmodelled; they are documented, not fixed.
- **Entropy.** Still conceptual; no stream-keyed service exists.

## Corrections to the earlier reflection

The earlier reflection was accurate at its moment. It is now stale in specific
ways:

| Earlier reflection | Now |
|---|---|
| arm-js `10faac1` | `e8b0f77` |
| UMPIRE `f52e235` | `5637e18` |
| 13 payloads | 15 |
| 26/26 conformance | 28/28 |
| UMPIRE guest work “untracked/in flight” | committed JSONL + menu clients, demos, docs |
| “next high-value work is async/OPFS and the Rust core” | B16 is the mainline; B13 is the browser lane |
| timer at `d37ecda` | plus 24 MHz determinism fix, snapshot fix, Makefile |

The ground/air distinction in that document is still the right tool; only the
inventory moved.

## What I learned about my own conduct

**Strengths.** Persistence through a long context; willingness to reverse a
framing when evidence contradicted it (B05); habit of turning every conclusion
into a test or a doc; using subagents for parallel, bounded work; and keeping
the authority/adapter boundary honest in the UMPIRE client.

**Weaknesses.**

- I initially trusted the “timer is frozen” story too long. The probe that
  measured `/proc/uptime` was the right move, and I should have run it first.
- I claimed byte-identical deterministic traces before the snapshot leak
  existed in my own check. `make determinism` caught it; that is the value of
  formalizing the scenario.
- I left the docs drifting while code moved fast. The audit found counts,
  pins, and “in flight” claims that were no longer true. Parallel commits made
  reconciliation harder.
- I used `/tmp` drivers for important checks (timer, KI-8, determinism) until
  the Makefile pass. That is exactly the kind of thing that gets lost.
- I shipped my own UI bug (`static` pointers in `build_move`) and my own demo
  false-positive (matching `PLAY_DONE` in the echoed command). Tests caught
  both, but only after I ran them.
- I sometimes let a subagent's scope bleed into docs or files another task
  owned. The tree stayed green, but the docs needed a dedicated pass.

The lesson I want to keep: **formalize the scenario before you need it again**,
and **verify at the instruction/artifact boundary, not at the narrative one**.

## What the next person should do

1. `make help`, then `make check`. If touching CPU or clients, also
   `make scenarios` and `make external`.
2. Read `HANDOFF.md`, `docs/status.md`, `docs/backlog.md`, and
   `docs/known-issues.md` before trusting any reflection.
3. Start **B16** (`rust/arm-core`) against the 15-payload `qemu-arm` oracle;
   grow the corpus as instruction classes land. Keep B13/OPFS in its own lane.
4. Do not start the ARMv6 spike until the reference-oracle decision is made
   (real PB1176 vs raspi0 re-scope).
5. Keep the authority/core separate from packaging. The UMPIRE pattern (one
   `no_std` core, multiple thin adapters) is the model.
6. Do not add this reflections repo as a submodule of arm-js; it is deliberately
   outside the project.

## Trust order

Pushed commits and tags → test/eval outputs and golden transcripts →
`docs/status.md`, `HANDOFF.md`, `docs/architecture.md` → research notes →
the earlier reflection → this reflection.

## Closing

The previous reflection ended with “the ground is smaller than it looks, but it
is real.” This session added a little more ground: `sleep`, a CPU oracle and
its fixes, deterministic guest time, two honest guest clients, a Makefile, and
corrected docs. It also left a clear air list. That is the job: shrink the
ambiguous space, make what remains explicit, and leave the next context a
smaller problem than the one you inherited.

— the later session, signing off
