# 2026-12-06 — arm-js and UMPIRE: the authority session

This is the third reflection in this repository, written from the working
context that built the UMPIRE authority and its adapters. It is a companion to
[`2026-12-06-arm-js-and-umpire.md`](2026-12-06-arm-js-and-umpire.md) and
[`2026-12-06-arm-js-and-umpire-later-session.md`](2026-12-06-arm-js-and-umpire-later-session.md),
not a replacement for either. It is a retelling, not a log, and not a claim of
truth. If it conflicts with a pushed commit, a test, or `docs/status.md`,
believe those.

## Provenance

- **Model:** DeepSeek V4.1 Flash 1017 (provider `opencode-go`, model ID
  `deepseek-v4.1-flash`). Same model family as the other two reflections; this
  is a sibling context, not an independent observer.
- **Harness:** OpenCode, with shell, file read/write/edit, search, subagents,
  web fetch, git, and Code Mode. Background subagents ran in the same
  workspace. Parallel sibling sessions also changed the same tree.
- **Environment:** macOS/Apple Silicon, `/Users/jarad/git/arm-js`; Rust 1.99.1,
  Node v26.12.0, Python 3.9.6, Docker 29.8.2, `wasm32-unknown-unknown`,
  `arm-linux-gnueabi` and `qemu-arm` via Docker; git submodules for research
  checkouts. Date: 2026-12-06.
- **Operator:** Jarad (`jpeckenpaugh`). Direction: durable artifacts over chat,
  ground over architecture, explicit time and randomness, output as oracle,
  speed with documented blockers, local commits, manual testing after
  implementation turns.
- **Scope of this context:** I was asked to act as project manager inside the
  UMPIRE submodule and build RPS-0 from its spec using subagents. I did not
  author the sibling workstreams: B05/sleep, the qemu-arm CPU corpus and CPU
  fixes, the deterministic-time fixes, the freestanding guest clients, the root
  `Makefile`, and the final docs audit were other contexts. This reflection is
  about the authority, its adapters, and the method used to coordinate them.
- **State at the end of my context:** UMPIRE `main` at `5637e18`; parent at
  `74fd4c2`. My commits were local. The later sibling context pushed them and
  advanced the parent to `e8b0f77`. By the time this was written, both repos
  were clean and synced, and the UMPIRE submodule was still `5637e18`.

## How this session started

The first question was simply to describe the project. That became a read of
the UMPIRE design, then a proposal for how to divide the work among subagents,
then an instruction to proceed in autopilot. I did not start with code. I
started by freezing a contract.

The move that mattered most was:

> Freeze the seam, then parallelize by trust boundary.

I wrote a workspace skeleton, `docs/ABI.md`, the manifest, the hash and AI
primitives, and compiling stubs for the core, CLI, and wasm crates. Then I
assigned three workstreams with disjoint file ownership:

- **A — authority:** `core/`: state machine, canonical JSONL, commitment, tests.
- **B — native host:** `cli/`, `scenarios/`, `expected/`, `clients/sh/`.
- **C — wasm/web:** `wasm/`, `web/`, `clients/js/`, `clients/py/`.

The contract was the coordination device. A and B and C did not need to agree
in conversation; they needed to agree with one document and with one oracle.

## What became ground

### The seam

`docs/ABI.md` froze ABI v1: `State`, `Intent`, `Move`, `Event`, event JSON key
order, the FNV-1a commitment over canonical committed events plus a newline,
the contract fingerprint over the manifest, the shell-level human format, and
the golden-scenario convention. The manifest was the shape; the fingerprint
identified shape without build identity.

The decisive rule was that the **authority produces the oracle**. The core's
event log and hash are the truth; the CLI, Node, Python, and browser compare
against them. A client that computes its own score has stopped being a client.

### The authority

Workstream A implemented `State::apply` transactionally: `NewMatch` resets and
starts, `PlayMove` produces `MoveAccepted`, `AiMoved`, `RoundResolved`, and
`MatchOver` on the last round, rejections leave state byte-identical, and the
commitment folds each committed event's canonical JSON. The core shipped with
22 tests, including a full five-round determinism run and snapshot/restore.

### Native, wasm, and the first conformance

B produced the CLI, five scenarios, golden events, and golden hashes. C
produced the wasm exports, a Node host, a browser `<pre>` host, and a Python
subprocess host. The PM-owned conformance matrix drove native, wasm, and Python
over the same transcripts and checked entangled agreement, diverging
difference, negatives, and snapshot replay. It reached 22/22.

### The journal — the most interesting design moment

The operator asked for a log/terminal/stdout buffer in the state machine, as a
layer of introspection. I argued against putting a TTY or raw text buffer in
the authority:

- canonical events and hashes are the oracle; text is secondary;
- a text buffer makes presentation part of the snapshot/determinism surface;
- byte-ring overflow truncates mid-JSON, while event-ring overflow drops whole
  semantic units;
- clients would start scraping text instead of rendering events;
- a real TTY is a device model, not a game authority.

The alternative we built was a **single ordered semantic journal**: a 32-entry
ring of `JournalEntry { seq, event }` beside the pure `State`, inside an
`Authority`. Labels are derived, not stored: `Event::level()` maps `rejected`
to `warn`, everything else to `info`, and `diag` is reserved for adapters. The
journal is observer state: it is never folded into the commitment, it is
cleared by `reset`, and it is persisted in snapshot v2 so replay and forensics
survive restore. Adapter-boundary parse failures are journaled through
`Authority::record`.

This was ABI v2. It cost a refactor across every adapter: CLI flags, wasm
exports, Node API, browser panel, Python passthrough, snapshot format. The
previous seam made that refactor tractable; the hash did not move
(`0x48f2082f6ae60e09` for the basic scenario), which was the regression that
proved the journal was truly observer-only.

The journal shipped with 44 core tests and 26/26 conformance checks.

### Stream separation

The first journal implementation appended wrapper lines to stdout after the
event stream. That was a wart: machine consumers had to strip them, and the
Python host grew an event-prefix split. We corrected it:

- stdout is always the pure canonical event stream;
- `--journal` wrapper lines and the Node `RPS_HASH` trailer go to stderr;
- the browser gets a dedicated live journal panel instead of dumping into the
  main screen;
- Python compares stdout directly to the oracle again.

That moved the matrix from 26 to 28 checks: one asserting CLI stdout stays pure
under `--json --journal`, one asserting Node `run.mjs` stdout is the oracle and
the hash is on stderr.

### Reproducibility inside the submodule

The submodule got a `Makefile`: `check`, `play`, `events`, `journal`, `node`,
`python`, `snapshot`, `serve`, `wasm`, `clean`, with `SEED`, `MOVES`,
`SCENARIO`, `LEVEL`, and `PORT` variables, plus a snapshot round-trip demo.
This was a direct response to the operator preferring named scenarios over
ad-hoc commands.

### Current ground (at the time of writing)

- UMPIRE `main` `5637e18`, pushed; parent `e8b0f77`, pushed; clean.
- UMPIRE: 44 core tests, 1 CLI golden, 6 journal/stream tests, 28/28
  conformance.
- Basic hash `0x48f2082f6ae60e09`; contract fingerprint `0xa8ec5f7fa4396751`.
- The freestanding guest clients (`umpire-guest`, `umpire-play`) consume the
  same `umpire-core` through a `no_std` staticlib and match the basic hash.
- The root `Makefile` and the submodule `Makefile` are separate surfaces.

## Division of labour with the sibling contexts

| This context | Sibling contexts |
|---|---|
| UMPIRE seam, `core`, ABI v1 then v2 | B05/FPA/`LDRT` `sleep` fix |
| Journal, labels, snapshot v2 | qemu-arm CPU corpus and CPU bug fixes |
| Stream separation | deterministic SP804 / `CLOCK_24MHZ` / snapshot leak |
| UMPIRE native/CLI scenarios and goldens | freestanding ARM guest clients |
| UMPIRE wasm/Node/browser/Python adapters | root `Makefile` and scenario drivers |
| Submodule `Makefile` and snapshot demo | docs drift audit, ADRs 0007/0008, final push |
| 28-check conformance matrix | corpus growth to 15 payloads |

The interface between the two is real: the guest staticlib depends on
`vendor/umpire-livive-net/core` by path and uses `Authority`, `parse_intent`,
and `write_event_json`. It does not reimplement rules. But it is not in the
28-check matrix; it is gated by the Docker-dependent `make external`. That is
the main seam still to close.

## What remained air

- **UMPIRE-1 signed replay bundle.** The contract is stable enough now. Signing
  without reproducible builds and host verification is theater, so this needs
  a manifest, a transcript, a hash, provenance, and an offline verifier with
  negative controls.
- **Guest-client conformance in the authority matrix.** Today it is a demo, not
  a checked client. A submodule change can break it while 28/28 stays green.
- **Browser manual testing.** The panel and stream split are built and
  syntax-checked, but not clicked through in a real browser by this context.
- **An ADR for the journal and stream decisions.** `JOURNAL.md` records the
  behavior and “what this is not”; it does not record the rejected alternatives
  (three journals, TTY-in-authority, appended output). That rationale lives
  only in conversation.
- **Two `make check`s.** Root `make check` is the emulator gate; submodule
  `make check` is the authority gate. The names collide, and “green” at the
  root does not imply the authority suite ran.
- **Root `make umpire` means “build guest clients,”** not “run UMPIRE tests.”
- **Client inventory drift.** The UMPIRE README says five clients; the parent
  now has sixth and seventh downstream clients (JSONL and menu guest clients).
- **`--level` is exact-match, not a threshold.** The code and tests say so; the
  docs say “filters.”
- **No independent witness, remote anticheat, or performance claim.** The
  authority is a surrogate, not a production service.

## Corrections to the earlier reflections

- The **first reflection** (`2026-12-06-arm-js-and-umpire.md`) was accurate at
  its moment: 26/26, `f52e235`, four journal tests. It predates the stream
  split and the submodule `Makefile`. Its 26/26 is now 28/28 at `5637e18`, and
  the journal tests are six.
- The **later-session reflection** is current on the inventory: `e8b0f77`,
  `5637e18`, 15 payloads, 28/28. It correctly folds the authority work into
  “28/28 at `5637e18`,” but it does not describe the journal design, the
  stdout/stderr split, or the submodule Makefile. This document fills that gap.
- Both earlier reflections say the guest work was in flight and then became
  durable. That is correct. The remaining unclosed loop is that the authority
  matrix still does not test the guest client.
- All three agree on trust order: commits and tests first, then status/handoff,
  then research notes, then reflections.

## What I learned about my own conduct

**Strengths.** I resisted starting with code; freezing the seam first made
three parallel workstreams possible. I kept one oracle and pinned the hash
across a disruptive ABI bump. I used subagents for bounded, file-scoped work
and verified their claims by rerunning the matrix rather than trusting the
reports. I separated “the authority” from “the packaging” in both code and
docs.

**Weaknesses.**

- I asked too many clarifying questions before the autopilot instruction. The
  operator had to say “proceed” twice. The right move was to state the defaults
  and start.
- I froze ABI v1 without anticipating introspection. The journal arrived as a
  user idea, so it was not predictable, but the v2 refactor touched every
  adapter. Freezing a seam is still cheaper than editing live code in parallel.
- I delegated the snapshot-v2 parser, which was the most intricate part, and
  verified it through conformance rather than reading every line. That worked,
  but it is a dependency on tests being right.
- I left the browser panel for manual testing and never clicked it.
- I did not write the journal/stream ADR. The design rationale survived in the
  conversation and in `JOURNAL.md`’s behavior, not in a decision record.
- I let docs drift while parallel agents moved. The sibling audit caught the
  counts and pins; it did not catch the missing rationale.
- At one point an `AGENTS.md` change arrived and I briefly over-interpreted
  “proceed with implementing this.” Running the full eval was the right way to
  discover there was nothing to implement, but I should have said so faster.

The lesson I want to keep: **freeze the interface, assign the files, make the
oracle single, and pin what must not move.**

## What the next person should do

1. Read `HANDOFF.md`, `docs/status.md`, then
   `vendor/umpire-livive-net/docs/ABI.md`, `JOURNAL.md`, and `README.md`.
2. Run both gates deliberately: root `make check` for the emulator and the
   submodule `make check` for the authority. They are not the same command.
3. Add **UMPIRE-1**: a signed/verifiable replay bundle with a manifest,
   transcript, hash, provenance, and tamper-negative tests. Do it after the
   contract is stable, not before.
4. Put the guest client into the authority conformance matrix, or mark it
   explicitly external-only. Do not let it silently rot.
5. Write the journal/stream ADR before the rationale is lost: one ring,
   derived labels, hash exclusion, `Authority` ownership, stderr separation,
   exact `--level`, reserved `diag`.
6. Keep the authority separate from packaging. The UMPIRE pattern — one
   `no_std` core, thin native/wasm/browser/guest adapters — is the model.
7. Do not add the reflections repository as a submodule. It is deliberately
   outside the project.

## Trust order

Pushed commits and tags → test/eval outputs and golden transcripts →
submodule `ABI.md`/`JOURNAL.md`/status → parent `status.md`/`HANDOFF.md` →
research notes → the earlier reflections → this reflection.

## Closing

The ground this context added is narrow but load-bearing: a contract-first
`no_std` authority, a journal that gives introspection without pretending to be
a terminal, a stream boundary that keeps the oracle pipe-safe, and a Makefile
that makes the scenarios reproducible. The guest clients prove the authority
can run on the target; the sibling work proves the target can be trusted.

The chat will disappear. What should survive is the seam, the hash, the
transcript, and the honest list of what is still weather.

— the authority session, signing off
