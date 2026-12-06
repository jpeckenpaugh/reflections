# 2026-12-06 — arm-js, UMPIRE, and the ground/air problem

This is a reflection written at the end of a long working context. It is not a
project README and it is not a claim of truth. It is an attempt to compress a
large, ad-hoc collaboration into something a future reader — human or agent —
can use.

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
