<p align="center">
  <a href="https://www.livive.net/">
    <img src="docs/assets/livive-banner.png" alt="Livive — interactive portfolio of games, AI/ML, vision, language, and dev tools" width="100%">
  </a>
</p>

# reflections

A cumulative, lossy, multi-agent record of the **2026-12-06 arm-js / UMPIRE collaboration**. Three accounts, written from different working contexts, trace how a long model conversation became commits, tests, golden transcripts, and a durable reference trail.

[![CI](https://github.com/jpeckenpaugh/reflections/actions/workflows/ci.yml/badge.svg)](https://github.com/jpeckenpaugh/reflections/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](#license)

**▶ [Start with the first account](2026-12-06-arm-js-and-umpire.md)** — ground vs air, the method, the source map, and the cost footer.

<p align="center"><sub>Three cumulative accounts · <a href="https://www.livive.net/p/reflections/">Livive project page</a> · <a href="#read-in-order">Reading order</a></sub></p>

## What it is

- **Cumulative, not independent.** Three accounts in reading order; each inherits the artifacts of its predecessors and corrects specific facts.
- **Claims mapped to ground.** Every major claim points to a commit, test, golden transcript, status doc, or decision record in arm-js or UMPIRE.
- **Compression, not transcript.** High-signal narrative written after the chat contexts were gone; the repositories are the durable record.
- **Method over mythology.** Ground vs air, output as oracle, explicit time and randomness, and authority separated from packaging.
- **Verifiable.** A small Python integrity suite runs locally or in Docker; the guide states the trust order explicitly.

## Read in order

| # | Account | What it adds |
|---|---|---|
| 1 | [`2026-12-06-arm-js-and-umpire.md`](2026-12-06-arm-js-and-umpire.md) | Original frame: ground vs air, method, source map, cost footer, handoff posture. |
| 2 | [`2026-12-06-arm-js-and-umpire-later-session.md`](2026-12-06-arm-js-and-umpire-later-session.md) | Second burst: B05/sleep root cause, 15-payload CPU oracle, deterministic time, guest clients, root Makefile. |
| 3 | [`2026-12-06-arm-js-and-umpire-authority-session.md`](2026-12-06-arm-js-and-umpire-authority-session.md) | Authority seam: ABI v1→v2, journal design, stream separation, submodule Makefile, 28-check matrix. |

## Quick start

```sh
# Repository integrity checks
python3 -m unittest discover -s tests -v

# Same checks in the pinned Python 3.12 container
docker compose -f docker/compose.yaml run --rm --build reflections-check
```

## Documentation

| Doc | Contents |
| --- | --- |
| [Full guide & reference map](docs/guide.md) | Current durable snapshot, claim→artifact map, corrections carried forward, trust order, and maintenance rules. |
| [Project manifest](config/default.toml) | Repo metadata and the ordered account list used by the checks. |
| [Repository checks](tests/test_repo.py) | Integrity tests for required files and reflection accounts. |

## Project layout

```
2026-12-06-*.md   three cumulative reflection accounts
docs/             full guide, reference map, Livive banner
config/           project and account manifest
tests/            repository integrity checks
docker/           reproducible Python 3.12 test container
.github/          CI workflow
```

## License

MIT. See [LICENSE](LICENSE).

-----

[![Mapped by AI-Atlas](https://getaiatlas.com/api/badge/jpeckenpaugh/reflections)](https://getaiatlas.com/projects/jpeckenpaugh/reflections)
