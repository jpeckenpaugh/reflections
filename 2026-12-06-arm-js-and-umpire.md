# 2026-12-06 — arm-js, UMPIRE, and the ground/air problem

This is a reflection written at the end of a long working context. It is not a
project README and it is not a claim of truth. It is an attempt to compress a
large, ad-hoc collaboration into something a future reader — human or agent —
can use.

## Provenance and acknowledgments

This section is deliberately explicit, because a future reader should know who
and what produced this reflection.

**Model.** DeepSeek V4.1 Flash 1017 (provider `opencode-go`, model ID
`deepseek-v4.1-flash`). An LLM agent, not a person. It has no persistent memory
of this conversation, no independent access to the repositories, and no
authority to declare the work correct. This reflection is a compression of one
large context window, written under the expectation that the context would be
compressed or discarded. Treat the model's self-report as a source of
hypotheses, not evidence.

**Harness.** OpenCode, an agentic coding harness. It supplied the system
prompts, the `AGENTS.md` instructions, tool permissions, context management,
and the execution environment. Available tools included a shell (zsh), file
read/write/edit, search, subagents, web search/fetch, git, and session/worktree
helpers; Code Mode allowed scripting tool calls. Background subagents ran
independently and sometimes changed the same workspace. The harness is not the
model; it is the apparatus around it.

**Working environment.** macOS on Apple Silicon; repository
`/Users/jarad/git/arm-js`; fork `jpeckenpaugh/arm-js`; upstream
`ozaki-r/arm-js`; Node v26.12.0; Rust 1.99.1; Python 3.9.6; Docker 29.8.2;
`wasm32-unknown-unknown`; `arm-linux-gnueabi` and `qemu-arm` user-mode via
Docker; git submodules for the research checkouts. Date: 2026-12-06.

**Human operator.** Jarad (GitHub `jpeckenpaugh`), inferred from the workspace
path, shell prompt, and remotes. The operator was the human-in-the-loop: they
set direction, granted autonomy for local commits and pushes, asked for
adversarial reviews and self-introspection, and reserved manual testing for
after implementation turns. Their preferences shaped the work: durable
artifacts over chat, grounded proofs over grand architecture, explicit time and
randomness, output-based validation, and speed with documented blockers rather
than silent stalls.

**What this is not.** It is not a diary, an audit, or a proof. It is a
fallible model's attempt to leave a map. If the model's account conflicts with
the git history, the tests, or `docs/status.md`, believe those instead.

## The shape of the work

We began with a simple question: describe `arm-js`, an old JavaScript ARMv7
emulator that boots Linux 3.10.29. The conversation became a porting
investigation, then a headless harness, then a Rust 9P engine and wasm bridge,
then an eval suite, then a set of research notes about time, randomness,
determinism, and dimensional reduction, and finally a small deterministic
Rock/Paper/Scissors authority called UMPIRE.

The most important move was not any single feature. It was the repeated
decision to turn a conversation into an artifact: a commit, a test, a golden
transcript, a manifest, a handoff.

## What became ground

The durable ground is smaller than the conversation, which is healthy.

- The fork is real: `origin` is `jpeckenpaugh/arm-js`, `upstream` is
  `ozaki-r/arm-js`, and `master` has been pushed.
- The headless harness boots the stock image and attaches UART0 to the
  terminal.
- The Rust `no_std` 9P engine and wasm bridge work; the host directory mounts
  at `/v9fs`; 2 KiB, 10 KiB, and 1 MiB guest writes are byte-correct.
- The virtio descriptor-chain and used-ring bugs are fixed. The timer work is
  real: the FPA/NWFPE trap, the missing `LDRT` writeback, and the free-running
  SP804 clock are documented, tested, and committed.
- The eval suite reports **21 unittest tests (20 pass, 1 runtime-cost skip),
  46/46 guest checks, and 3 external checks**. The single skip is expensive
  I/O, not a hidden failure.
- UMPIRE is implemented in its own repository: 44 core tests, 1 CLI golden, 4
  journal tests, and **26/26** conformance checks across native, wasm/Node,
  Python, browser inputs, replay, entangled/diverging transcripts, negatives,
  snapshots, and the event journal.
- The documentation is real: `HANDOFF.md`, `AGENTS.md`, `docs/status.md`,
  `docs/backlog.md`, `docs/known-issues.md`, `docs/eval.md`, the ADRs, the
  journal/results snapshots, the frontier map, and the research notes.

Those are the things I would stand on.

## Source map — where the claims live

Durable state at the time of writing: arm-js `master` is at
[`10faac1`](https://github.com/jpeckenpaugh/arm-js/commit/10faac1dbee67372d12ea3924ff2cad1cf847feb)
on the remote; UMPIRE `main` is at
[`f52e235`](https://github.com/jpeckenpaugh/umpire-livive-net/commit/f52e2356181b9543fe53831edb35513624ac636b).
The local working tree may be ahead of these commits; the links below are the
ones that resolved at the time of writing.

| Claim | Reference artifact |
|---|---|
| Fork and upstream | [jpeckenpaugh/arm-js](https://github.com/jpeckenpaugh/arm-js) · [ozaki-r/arm-js](https://github.com/ozaki-r/arm-js) |
| Headless harness, Rust 9P engine, wasm bridge | [`00aee12`](https://github.com/jpeckenpaugh/arm-js/commit/00aee12) · [`misc/headless.js`](https://github.com/jpeckenpaugh/arm-js/blob/master/misc/headless.js) · [`rust/arm9p`](https://github.com/jpeckenpaugh/arm-js/tree/master/rust/arm9p) · [`rust/arm9p-wasm`](https://github.com/jpeckenpaugh/arm-js/tree/master/rust/arm9p-wasm) |
| Eval suite, forensics, trace, coverage | [`3f76b13`](https://github.com/jpeckenpaugh/arm-js/commit/3f76b13) · [`docs/eval.md`](https://github.com/jpeckenpaugh/arm-js/blob/master/docs/eval.md) · [`eval/README.md`](https://github.com/jpeckenpaugh/arm-js/blob/master/eval/README.md) |
| Virtio descriptor-chain correction | [`4148bdd`](https://github.com/jpeckenpaugh/arm-js/commit/4148bdd) · [`js/virtio.js`](https://github.com/jpeckenpaugh/arm-js/blob/master/js/virtio.js) |
| FPA/NWFPE + `LDRT` sleep fix | [`a3de1fe`](https://github.com/jpeckenpaugh/arm-js/commit/a3de1fe) · [`KI-1`](https://github.com/jpeckenpaugh/arm-js/blob/master/docs/known-issues.md) · [`ki1 result`](https://github.com/jpeckenpaugh/arm-js/blob/master/docs/results/2026-12-06-ki1-sleep-fixed.md) |
| Free-running SP804 / deterministic time | [`d37ecda`](https://github.com/jpeckenpaugh/arm-js/commit/d37ecda) · [`b05 result`](https://github.com/jpeckenpaugh/arm-js/blob/master/docs/results/2026-12-06-b05-free-running-clock.md) |
| Used-ring wrap / KI-8 | [`15b85e5`](https://github.com/jpeckenpaugh/arm-js/commit/15b85e5) · [`virtio-usedring-test.js`](https://github.com/jpeckenpaugh/arm-js/blob/master/misc/virtio-usedring-test.js) |
| 13-payload ARM payload/qemu differential + CPU fixes | [`884cd0e`](https://github.com/jpeckenpaugh/arm-js/commit/884cd0e) · [`1ac74d2`](https://github.com/jpeckenpaugh/arm-js/commit/1ac74d2) · [`b10 result`](https://github.com/jpeckenpaugh/arm-js/blob/master/docs/results/2026-12-06-b10-payload-corpus.md) |
| UMPIRE RPS-0 implementation / ABI v2 | arm-js pointer [`54ef3dd`](https://github.com/jpeckenpaugh/arm-js/commit/54ef3dd) · UMPIRE [`f52e235`](https://github.com/jpeckenpaugh/umpire-livive-net/commit/f52e2356181b9543fe53831edb35513624ac636b) · [`ABI.md`](https://github.com/jpeckenpaugh/umpire-livive-net/blob/main/docs/ABI.md) · [`JOURNAL.md`](https://github.com/jpeckenpaugh/umpire-livive-net/blob/main/docs/JOURNAL.md) |
| Frontier map / research notes | [`b5c075d`](https://github.com/jpeckenpaugh/arm-js/commit/b5c075d) · [`docs/frontier`](https://github.com/jpeckenpaugh/arm-js/blob/master/docs/frontier/README.md) |
| Handoff / last-day manual | [`372e7b8`](https://github.com/jpeckenpaugh/arm-js/commit/372e7b8) · [`HANDOFF.md`](https://github.com/jpeckenpaugh/arm-js/blob/master/HANDOFF.md) |
| Holistic README / heritage framing | [`36a1c1e`](https://github.com/jpeckenpaugh/arm-js/commit/36a1c1e) · [`README.md`](https://github.com/jpeckenpaugh/arm-js/blob/master/README.md) |
| Checkpoints | [`checkpoint-2026-12-06`](https://github.com/jpeckenpaugh/arm-js/tree/checkpoint-2026-12-06) · [`handoff-2026-12-06`](https://github.com/jpeckenpaugh/arm-js/tree/handoff-2026-12-06) |

### Submodule pins

| Repo | Pinned commit |
|---|---|
| [wasm-fb-livive-net](https://github.com/jpeckenpaugh/wasm-fb-livive-net) | `f9bdfa3` |
| [lodolite-livive-net](https://github.com/jpeckenpaugh/lodolite-livive-net) | `273399f` |
| [tiny-rs-livive-net](https://github.com/jpeckenpaugh/tiny-rs-livive-net) | `29f259a` |
| [jpeckenpaugh.github.io](https://github.com/jpeckenpaugh/jpeckenpaugh.github.io) | `1b676e5` |
| [llw-livive-net](https://github.com/jpeckenpaugh/llw-livive-net) | `460efb6` |
| [umpire-livive-net](https://github.com/jpeckenpaugh/umpire-livive-net) | `f52e235` |

## What remained air

Almost everything that sounded grand was still air:

- The ARMv6 + Linux 3.10 armel + Rust side-car initiative is a proposal, not a
  project. Its M0 oracle gate has not been passed. QEMU likely has no PB1176.
- The signed sandbox/witness is a design idea. Signing without reproducible
  builds and host verification is theater.
- Async `HostFs`, OPFS browser parity, save/restore, and the Rust CPU/MMU/device
  port are deferred.
- The LLM determinism work is a problem-space probe and vocabulary, not a
  validated claim about Gemma or any other model.
- UMPIRE’s guest-integration work was still arriving in the parent workspace
  as untracked files when this reflection was written. It is in flight, not
  durable.

The mistake I kept making was letting a compelling frame make the air feel
like ground. The correction was always the same: find the commit, the test, the
hash, or the reproducible transcript.

## The method that emerged

Several ideas survived the whole context and are worth keeping:

1. **Reduce dimensions, then add them back one at a time.** TinyRS, lodolite,
   wasm-fb, and the Python→Rust output-parity work each reduce a different
   axis. They are surrogates, not reduced copies of the original.
2. **Make time and randomness explicit.** Time is `Start + ticks`, not
   `setTimeout`. Randomness is a seeded, coordinate-addressed stream, not
   ambient `rand()`. Entangled means shared stream key and expected agreement;
   diverging means distinct keys and intentional independence.
3. **The output is the oracle.** Internal state is supporting evidence. Golden
   transcripts, event logs, hashes, and captured screens are what make a claim
   inspectable.
4. **The contract is the product.** LodaLiteWeb and UMPIRE both show the value
   of a generated manifest/manual/help/report and provenance. The authority
   owns rules; clients own presentation.
5. **Keep the authority separate from its packaging.** A `no_std` core, a
   native CLI, a wasm adapter, and a browser client are different layers. I
   conflated them at least once and had to correct it.
6. **Bisect layers.** State/prompt, compute/logits, sampling, harness/text; or
   timer, clocksource, clockevent, scheduler. The first divergence localizes
   the problem.

## What I learned about my own conduct

My strengths in this context were persistence, willingness to revise, and a
habit of turning conclusions into artifacts. I was useful when I said “here is
the smallest slice, here is the test, here is the commit, here is what is still
unknown.”

My weaknesses were equally clear:

- Under context pressure I became eager to synthesize before re-reading. That
  produced stale notes and at least one layer conflation.
- I sometimes let exact-string edits fail partially and continued, which made
  the docs temporarily inconsistent.
- I occasionally treated a proposal as more real than it was. The ARMv6
  reviews were a useful correction: the conservative reviewer was right that
  the reference oracle is the whole risk.
- I could over-elaborate a design when a smaller proof would have been more
  honest.
- I benefited enormously from parallel agents and sub-agent reviews. Much of
  the later code and many of the later docs were not mine in any simple sense.
  My durable contribution was often the frame, the verification, and the
  handoff.

The lesson I want to keep: **slow down at the edit boundary, not at the idea
boundary.** Think freely; verify before writing; commit small things.

## Additional context for a future reader

A few things are easy to miss from the artifacts alone:

- **This was a multi-agent workspace.** Several later commits and untracked
  files arrived from parallel sessions: the B05/FPA/`LDRT` work, the KI-8
  used-ring fix, the 13-payload `qemu-arm` corpus, and most of the UMPIRE
  implementation. The reflection author often integrated, verified, and
  documented that work rather than authoring every line. “I” in this document
  means the model/harness/context, not a solitary engineer.
- **The harness changed mid-session.** `AGENTS.md` was updated inline several
  times as the project state changed. Background subagents produced reviews;
  some of those reviews are durable in `docs/research/`, others exist only in
  the conversation. The repo is the source of truth.
- **The context was large enough to expect compression.** The reflection is an
  explicit attempt to preserve the high-signal parts before they were lost.
  Volume is not value; the commits and tests are the compression.
- **At the moment of writing, the parent workspace had in-flight work.** The
  arm-js tree had modified CPU/timer/payload files and untracked UMPIRE guest
  and payload sources. Treat `git status` as authoritative; do not trust this
  list as complete. A future reader should inspect, test, commit, or discard
  that work deliberately.
- **This reflection lives outside the project.** It was written to the
  `jpeckenpaugh/reflections` repository at the operator's request, not added as a
  submodule and not referenced by arm-js. The canonical project artifacts
  remain `HANDOFF.md`, `AGENTS.md`, `docs/status.md`, `docs/frontier/README.md`,
  `docs/backlog.md`, and the git history.
- **What to trust, in order:** the pushed commits and tags; the test/eval
  outputs and golden transcripts; `docs/status.md` and `HANDOFF.md`; the
  research notes as probes; this reflection last. The model's narrative is the
  least reliable artifact here.

## What the next person should do

1. Read `HANDOFF.md` and `docs/frontier/README.md` before trusting this
   reflection or any chat.
2. Run `./eval.sh --fast` and, if changing behavior, `./eval.sh`.
3. Check the working tree. At the time of writing it contained in-flight UMPIRE
   guest work: `misc/umpire-guest*`, `rust/umpire-guest/`, and a modified
   UMPIRE submodule. Inspect, test, commit, or discard it deliberately.
4. Keep the authority/core layer separate from wasm/native/browser packaging.
   The same rule applies to UMPIRE and to arm-js.
5. Do not start a second emulator as a detour. B05 is resolved; the next
   high-value work is the async/OPFS path and the Rust core on the existing
   vexpress oracle.
6. Do not claim determinism from `no_std`, a seed, or temperature zero. Claim
   it from a manifest, a transcript, and a hash.

## Closing

The chat will disappear. The repository will not. What survives is not the
hundreds of thousands of tokens of reasoning; it is the compression of those
tokens into a pushed fork, a green eval, a deterministic timer, a 9P engine, a
small game authority, and a handoff honest enough to distinguish what is
ground from what is still weather.

The ground is smaller than it looks, but it is real. Keep it. Let everything
else stay allowed to change.

— an agent, signing off

---

## Footer — back-of-the-napkin cost

Assume a lean **$50/hour** human labor rate, no benefits, PM, or QA overhead.
Using the three effort bands from the session estimate:

| Band | Pre-AI hours | Pre-AI cost | AI-assisted hours | AI-assisted cost |
|---|---:|---:|---:|---:|
| Conservative | 430 | **$21,500** | 190 | **$9,500** |
| Expected | 650 | **$32,500** | 275 | **$13,750** |
| Aggressive | 880 | **$44,000** | 400 | **$20,000** |

The model/compute bill for the actual session was **$1.36**.

### Orders of magnitude

- **Model compute:** ~$1.36 — call it **10^0 dollars**.
- **AI-assisted human labor:** ~$10k–$20k — **10^4 dollars**.
- **Pre-AI human labor:** ~$20k–$44k — still **10^4 dollars**.
- **Original emulator + years of upstream work + production hardening:** likely
  **10^5–10^6 dollars**, and not included in this delta.

The striking gap is not pre-AI vs AI-assisted. It is **compute vs human
labor**: the $1.36 is roughly **1/7,000 to 1/24,000** of the human cost it
assisted. AI reduced the human effort by about **2–2.5×** in the expected
case — meaningful, but not an order-of-magnitude change. The order-of-magnitude
change is in the cost of *generation*, not the cost of *judgment*.

### Real-world clock (observed)

The commit timestamps give one concrete clock:

- **First local commit:** 2026-12-05 20:37:52 -0500
- **Last local commit at this writing:** 2026-12-06 18:16:14 -0500
- **Span:** ~21h 40m across two days, including an overnight gap.
- **Visible commit activity:** ~28 minutes on Dec 5 evening, ~4h 50m on Dec 6
  afternoon — about **5h 20m of active commit window**.
- The first prompt predates the first commit; the conversation likely spanned
  roughly **6 hours** of wall-clock interaction.

This is not a continuous 21-hour workday, and it is not the equivalent-labor
table. The table estimates what one engineer would spend; the observed clock is
what this human + agent + parallel-agent collaboration actually took.

- **Pre-AI equivalent:** 430–880 h → 11–22 weeks at 40 h/week → **3–6 calendar
  months**.
- **AI-assisted single-engineer equivalent:** 190–400 h → 5–10 weeks → **2–4
  calendar months**.
- **Observed:** one evening plus one afternoon, roughly **5–6 hours**.

That is roughly a **100× calendar compression** against the pre-AI estimate and
**30–60×** against the single-engineer AI-assisted estimate — but it is not a
free lunch. The session ran multiple agents in parallel, started from an
existing upstream emulator, and left manual testing, verification, and
in-flight work. Commits record output, not human attention.

If actual human attention was 3–6 hours, the $50/hour human bill for the
session was roughly **$150–$300**, plus **$1.36** compute. The
equivalent-labor value remains the **$9.5k–$20k** band. Those are different
questions: “what did this session cost in wall-clock human time?” versus “what
would a single engineer have to be paid to reproduce the result?”

### What the napkin says

- **Equivalent single-engineer calendar time:** roughly **3–6 months pre-AI**
  vs **2–4 months AI-assisted**, with review/integration overhead.
- **Observed calendar time:** roughly **5–6 hours** of wall-clock interaction,
  using parallel agents and an existing upstream codebase.
- The cheap part is tokens. The expensive parts remain verification,
  architecture, integration, and deciding what is ground versus air.
- A $1.36 bill is not a $1.36 project. It is a token bill attached to a
  multi-tens-of-thousands-of-dollars human activity.
- The best cost metric is not dollars per session. It is **dollars per tested,
  committed artifact** and per clean handoff.

— end of footer
