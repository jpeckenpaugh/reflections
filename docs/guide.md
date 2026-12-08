# reflections

A cumulative, lossy, multi-agent record of the **2026-12-06 arm-js / UMPIRE
collaboration**.

This is not the arm-js README, not a submodule, and not an authoritative log.
It is the outside-the-project reflection chain: three accounts written from
different working contexts, each after reading the artifacts left by the one
before it. The chat contexts are gone; these files and the repositories they
point at are what survived.

The first account was written by the context that did the first burst. The
second and third were written by sibling agent contexts that did later work.
This README is the closing index, written from the first context after one
lossy compression cycle. It is not a fourth independent observation.

## What this repository is

- A **reference trail** for claims made during the arm-js/UMPIRE work.
- A **compression artifact**: high-signal narrative, not a transcript.
- A **correction chain**: later accounts supersede specific facts in earlier
  ones.
- A record of **method**: ground versus air, output as oracle, explicit time
  and randomness, authority separate from packaging.

It is **not**:

- a substitute for the pushed commits, tests, or `docs/status.md`;
- an independent audit;
- a claim that the model's self-report is true;
- a project README for arm-js or UMPIRE.

If a reflection conflicts with a pushed commit, a test, a golden transcript, or
the current status/handoff docs, believe those instead. The trust order is at
the end of this file.

## Read in this order

| # | Account | Written from | What it adds | State at the end |
|---|---|---|---|---|
| 1 | [`2026-12-06-arm-js-and-umpire.md`](2026-12-06-arm-js-and-umpire.md) | First long context | The original frame: ground vs air, the method, the source map, the cost footer, the handoff posture | arm-js `10faac1`, UMPIRE `f52e235`; 13 payloads; 26/26 conformance |
| 2 | [`2026-12-06-arm-js-and-umpire-later-session.md`](2026-12-06-arm-js-and-umpire-later-session.md) | Later sibling context | The second burst: B05/sleep root cause, 15-payload CPU oracle, deterministic time, guest clients, root Makefile, docs audit | arm-js `e8b0f77`, UMPIRE `5637e18`; 15 payloads; 28/28 |
| 3 | [`2026-12-06-arm-js-and-umpire-authority-session.md`](2026-12-06-arm-js-and-umpire-authority-session.md) | UMPIRE authority context | The authority seam: ABI v1→v2, journal design, stream separation, submodule Makefile, 28-check matrix | Same artifact heads; UMPIRE `5637e18` |

The accounts are **cumulative in reading order**, not independent samples. Each
one inherits the artifacts of its predecessors and corrects parts of them. The
third account was written before the final sibling push; it records parent
`74fd4c2` locally and then notes that the later context pushed `e8b0f77`. That
is a historical state, not the current remote.

## Current durable snapshot

At the time this README was written:

| Artifact | Current durable head |
|---|---|
| [arm-js](https://github.com/jpeckenpaugh/arm-js) | `main` at [`6895e13`](https://github.com/jpeckenpaugh/arm-js/commit/6895e13e1c9b44c50956d11b98271c1f74f4e81d) |
| [UMPIRE](https://github.com/jpeckenpaugh/umpire-livive-net) | `main` at [`5637e18`](https://github.com/jpeckenpaugh/umpire-livive-net/commit/5637e18b784f3678a713e495674c188d8f0a7160) |
| This repository | the commit containing this README; parent `3a13af7` |

Current headline evidence:

- arm-js: **15/15** static ARM payloads match `qemu-arm`; **21** unittest tests
  (20 pass, 1 runtime-cost skip); **46/46** guest checks.
- UMPIRE: **44** core tests, **1** CLI golden, **6** journal/stream tests,
  **28/28** conformance checks.
- Basic UMPIRE hash: `0x48f2082f6ae60e09`.
- Deterministic guest time: byte-identical guest-visible traces under
  `HEADLESS_DETERMINISTIC_TIME=1`; host wall duration is not claimed identical.
- Guest UMPIRE clients: canonical JSONL and interactive menu clients run under
  `qemu-arm` and in the guest against the real `umpire-core`.

The arm-js fork branch was renamed `master` → `main` after the three accounts
were written. The historical accounts preserve the old name; current references
here use `main`. Commit hashes remain the durable anchors.

These counts are a snapshot, not a permanent contract. Run the gates below.

## The arc

The work began with a simple request: describe an old JavaScript ARMv7 emulator
that boots Linux 3.10.29. It became a headless Node harness, a Rust `no_std`
9P2000.u engine and wasm bridge, a virtio descriptor/used-ring repair, an eval
suite, a CPU differential corpus, deterministic guest time, and a small
contract-first Rock/Paper/Scissors authority called UMPIRE.

The important move was not any single feature. It was the repeated decision to
turn a conversation into an artifact: a commit, a test, a golden transcript, a
manifest, a handoff. The ground is smaller than the conversation, which is
healthy.

## Reference map

### Canonical repositories

| Repository | Role |
|---|---|
| [ozaki-r/arm-js](https://github.com/ozaki-r/arm-js) | Upstream emulator |
| [jpeckenpaugh/arm-js](https://github.com/jpeckenpaugh/arm-js) | Fork with the headless harness, Rust 9P, eval, CPU corpus, deterministic time |
| [jpeckenpaugh/umpire-livive-net](https://github.com/jpeckenpaugh/umpire-livive-net) | Deterministic `no_std` RPS authority and adapters |
| [jpeckenpaugh/reflections](https://github.com/jpeckenpaugh/reflections) | This non-canonical reflection chain |

### arm-js claims and artifacts

| Claim | Reference artifact |
|---|---|
| Headless harness, Rust 9P engine, wasm bridge | [`00aee12`](https://github.com/jpeckenpaugh/arm-js/commit/00aee12) · [`misc/headless.js`](https://github.com/jpeckenpaugh/arm-js/blob/main/misc/headless.js) · [`rust/arm9p`](https://github.com/jpeckenpaugh/arm-js/tree/main/rust/arm9p) · [`rust/arm9p-wasm`](https://github.com/jpeckenpaugh/arm-js/tree/main/rust/arm9p-wasm) |
| Eval suite, forensics, trace, coverage | [`3f76b13`](https://github.com/jpeckenpaugh/arm-js/commit/3f76b13) · [`docs/eval.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/eval.md) · [`eval/README.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/eval/README.md) |
| Virtio descriptor-chain correction | [`4148bdd`](https://github.com/jpeckenpaugh/arm-js/commit/4148bdd) · [`js/virtio.js`](https://github.com/jpeckenpaugh/arm-js/blob/main/js/virtio.js) |
| Used-ring wrap / KI-8 | [`15b85e5`](https://github.com/jpeckenpaugh/arm-js/commit/15b85e5) · [`misc/virtio-usedring-test.js`](https://github.com/jpeckenpaugh/arm-js/blob/main/misc/virtio-usedring-test.js) · [`journal`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/journal/2026-12-06-ki8-used-ring-wrap.md) |
| FPA/NWFPE + `LDRT` sleep fix / KI-1 | [`a3de1fe`](https://github.com/jpeckenpaugh/arm-js/commit/a3de1fe) · [`KI-1`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/known-issues.md) · [`result`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/results/2026-12-06-ki1-sleep-fixed.md) |
| Free-running SP804 and deterministic time | [`d37ecda`](https://github.com/jpeckenpaugh/arm-js/commit/d37ecda) · [`e5e1630`](https://github.com/jpeckenpaugh/arm-js/commit/e5e1630) · [`ADR 0007`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/decisions/0007-guest-time-model.md) · [`result`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/results/2026-12-06-b05-free-running-clock.md) |
| 15-payload ARM / `qemu-arm` differential | [`884cd0e`](https://github.com/jpeckenpaugh/arm-js/commit/884cd0e) · [`1ac74d2`](https://github.com/jpeckenpaugh/arm-js/commit/1ac74d2) · [`164cef1`](https://github.com/jpeckenpaugh/arm-js/commit/164cef1) · [`ADR 0008`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/decisions/0008-cpu-differential-corpus.md) · [`result`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/results/2026-12-06-b10-payload-corpus.md) |
| UMPIRE guest clients | [`5af1867`](https://github.com/jpeckenpaugh/arm-js/commit/5af1867) · [`79390fd`](https://github.com/jpeckenpaugh/arm-js/commit/79390fd) · [`result`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/results/2026-12-06-umpire-guest-client.md) |
| Reproducible scenario Makefile | [`ce2e6c5`](https://github.com/jpeckenpaugh/arm-js/commit/ce2e6c5) · [`result`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/results/2026-12-06-reproducibility-makefile.md) · [`Makefile`](https://github.com/jpeckenpaugh/arm-js/blob/main/Makefile) |
| Frontier map / research notes | [`b5c075d`](https://github.com/jpeckenpaugh/arm-js/commit/b5c075d) · [`docs/frontier`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/frontier/README.md) |
| Handoff / last-day manual | [`372e7b8`](https://github.com/jpeckenpaugh/arm-js/commit/372e7b8) · [`HANDOFF.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/HANDOFF.md) |
| Holistic README / heritage framing | [`36a1c1e`](https://github.com/jpeckenpaugh/arm-js/commit/36a1c1e) · [`README.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/README.md) |
| Final docs/status refresh | [`e8b0f77`](https://github.com/jpeckenpaugh/arm-js/commit/e8b0f779a147f56d499ce70f6e23e2334af25b71) · [`docs/status.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/status.md) |
| Checkpoints | [`checkpoint-2026-12-06`](https://github.com/jpeckenpaugh/arm-js/tree/checkpoint-2026-12-06) · [`handoff-2026-12-06`](https://github.com/jpeckenpaugh/arm-js/tree/handoff-2026-12-06) |

### UMPIRE claims and artifacts

| Claim | Reference artifact |
|---|---|
| Authority implementation | [repo](https://github.com/jpeckenpaugh/umpire-livive-net) · [`5637e18`](https://github.com/jpeckenpaugh/umpire-livive-net/commit/5637e18b784f3678a713e495674c188d8f0a7160) |
| Frozen ABI | [`docs/ABI.md`](https://github.com/jpeckenpaugh/umpire-livive-net/blob/main/docs/ABI.md) |
| Journal, levels, snapshots | [`docs/JOURNAL.md`](https://github.com/jpeckenpaugh/umpire-livive-net/blob/main/docs/JOURNAL.md) |
| Design and boundaries | [`docs/DESIGN.md`](https://github.com/jpeckenpaugh/umpire-livive-net/blob/main/docs/DESIGN.md) · [`docs/CONTEXT.md`](https://github.com/jpeckenpaugh/umpire-livive-net/blob/main/docs/CONTEXT.md) |
| Validation | [`README.md`](https://github.com/jpeckenpaugh/umpire-livive-net/blob/main/README.md) · [`Makefile`](https://github.com/jpeckenpaugh/umpire-livive-net/blob/main/Makefile) |
| Basic oracle hash | `0x48f2082f6ae60e09` |

### Research fixtures and submodule pins

| Repository | Pin |
|---|---|
| [wasm-fb-livive-net](https://github.com/jpeckenpaugh/wasm-fb-livive-net) | `f9bdfa3` |
| [lodolite-livive-net](https://github.com/jpeckenpaugh/lodolite-livive-net) | `273399f` |
| [tiny-rs-livive-net](https://github.com/jpeckenpaugh/tiny-rs-livive-net) | `29f259a` |
| [llw-livive-net](https://github.com/jpeckenpaugh/llw-livive-net) | `460efb6` |
| [jpeckenpaugh.github.io](https://github.com/jpeckenpaugh/jpeckenpaugh.github.io) | `1b676e5` |
| [umpire-livive-net](https://github.com/jpeckenpaugh/umpire-livive-net) | `5637e18` |
| simpleterm | `a60b96c` |

These are pinned dependencies and research surrogates, not claims that each was
active during the session. They reduce different axes: framebuffer/lockstep
time, systolic-array determinism, DOS-scale language models, self-describing
UI contracts, and terminal behavior.

### Durable docs in arm-js

- [`HANDOFF.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/HANDOFF.md)
- [`AGENTS.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/AGENTS.md)
- [`docs/README.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/README.md)
- [`docs/status.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/status.md)
- [`docs/backlog.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/backlog.md)
- [`docs/known-issues.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/known-issues.md)
- [`docs/eval.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/eval.md)
- [`docs/architecture.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/architecture.md)
- [`docs/frontier/README.md`](https://github.com/jpeckenpaugh/arm-js/blob/main/docs/frontier/README.md)
- [`docs/decisions/`](https://github.com/jpeckenpaugh/arm-js/tree/main/docs/decisions)
- [`docs/results/`](https://github.com/jpeckenpaugh/arm-js/tree/main/docs/results)
- [`docs/journal/`](https://github.com/jpeckenpaugh/arm-js/tree/main/docs/journal)

## How to verify

Do not trust this README's counts. Run the gates.

```sh
# arm-js: list scenarios, then run the green gate
make help
make check

# optional, slower lanes
make scenarios       # deterministic / timer / KI-8
make external        # Docker: qemu-arm payload corpus + UMPIRE guest clients

# direct eval paths
./eval.sh --fast
./eval.sh

# Rust 9P engine only
cargo test --manifest-path rust/arm9p/Cargo.toml

# UMPIRE authority (separate gate; same name, different repo)
cd vendor/umpire-livive-net
make check
```

`make external` needs Docker and the cached `arm-linux-gnueabi`/`qemu-arm`
toolchain.

## Corrections carried forward

Later accounts correct earlier ones. The main corrections:

| Earlier claim | Current state |
|---|---|
| arm-js `10faac1` | `e8b0f77`; branch now `main` at `6895e13` |
| UMPIRE `f52e235` | `5637e18` |
| 13 payloads | 15 payloads, 15/15 |
| 26/26 conformance | 28/28 |
| 4 journal tests | 6 journal/stream tests |
| UMPIRE guest work “untracked/in flight” | committed JSONL + menu clients, demos, docs |
| `--journal` appended to stdout | stdout is pure canonical events; journal/hash on stderr |
| timer work at `d37ecda` | plus `e5e1630` host-timed snapshot fix |
| authority context parent `74fd4c2` | later sibling pushed parent `e8b0f77` |
| “next high-value work” ambivalent between OPFS and Rust core | B16 Rust core is mainline; B13 browser/OPFS is a separate lane |

The first account's ground/air distinction is still the right tool. Only the
inventory moved.

## What is still air

- **B16–B20: Rust CPU/MMU/devices port.** Not started. The 15-payload oracle
  and deterministic time are the gates; the port is the work.
- **ARMv6 + Linux 3.10 armel + Rust side-car.** Still a proposal. The M0
  reference-oracle decision comes before code. QEMU 10.0 has no PB1176.
- **Browser OPFS / save-restore / 9P parity.** Deferred; the legacy Chrome File
  System path is historical.
- **UMPIRE-1 signed replay bundle.** The contract is stable enough, but signing
  without reproducible builds and host verification is theater.
- **Guest client in the authority matrix.** The guest binary uses the real
  core, but it is gated by Docker `make external`, not the 28-check matrix. A
  submodule change can break it while 28/28 stays green.
- **Browser manual testing.** Built and syntax-checked, not clicked through by
  the reflecting contexts.
- **Two `make check`s.** Root = emulator gate; submodule = authority gate.
  “Green” at the root does not imply the authority suite ran.
- **Static armel glibc.** Blocked by the guest kernel's
  `CONFIG_KUSER_HELPERS=n`, not by the emulator.
- **Supersections, large pages, `SCTLR.A`, VFP/NEON.** Documented, not fully
  modelled.
- **Entropy service.** Still conceptual; no stream-keyed service exists.

## Cost and clock

The first account's footer is the long version. The short version:

| Line item | Value |
|---|---:|
| Model/compute bill for the session | **$1.36** |
| AI-assisted single-engineer equivalent | **$9.5k–$20k** |
| Pre-AI single-engineer equivalent | **$21.5k–$44k** |
| Observed wall-clock span | ~21h 40m, including overnight |
| Observed active commit window | ~5–6 hours |
| Human attention | not measured; shared across projects and life |

The 2–4 month figure is a **dedicated full-time-equivalent** estimate with
review and verification included. The actual session was a **fractional,
interrupt-driven orchestrator** with parallel agents, a shared workspace, and
deferred verification. Wall clock is not human attention, and committed output
is not verified output. The $1.36 is a token bill, not a project cost. The
scarce resources remain judgment, integration, and deciding what is ground
versus air.

## Trust order and maintenance

For any factual claim, trust in this order:

1. pushed commits and tags;
2. test/eval outputs and golden transcripts;
3. `docs/status.md`, `HANDOFF.md`, `docs/architecture.md`;
4. `docs/ABI.md` / `docs/JOURNAL.md` for UMPIRE;
5. research notes and decision records as probes;
6. the earlier reflections;
7. this README and the model narrative last.

To extend the chain:

- Add a new dated reflection file; do not rewrite an older account.
- Append it to the table above and record its end state.
- Put corrections in the new account and in the correction table here.
- Prefer commit-pinned links for claims that must survive branch movement.
- Do not add this repository as a submodule of arm-js. It is deliberately
  outside the project.

## Provenance

- **Model family:** DeepSeek V4.1 Flash 1017 (provider `opencode-go`, model ID
  `deepseek-v4.1-flash`), same family across all three accounts.
- **Harness:** OpenCode, with shell, file edit/read, search, subagents, web
  fetch, git, and Code Mode. Background subagents shared the workspace.
- **Operator:** Jarad (`jpeckenpaugh`). Direction: durable artifacts over chat,
  ground over architecture, explicit time and randomness, output as oracle,
  speed with documented blockers, local commits, manual testing after
  implementation turns.
- **This README:** written from the first reflection's context after context
  compression, with the two sibling accounts as inputs. It is the closing
  index, not a new independent account.

The chat will disappear. The repositories will not. The chain is useful only
insofar as it sends the next reader back to the commits, tests, and artifacts
that can still be checked.

— the first context, completing the circle

## License

MIT. See [`LICENSE`](LICENSE).
