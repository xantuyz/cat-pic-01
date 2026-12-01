[![make.fun · u-mfnakmal-cutest-cat-picture-showdown-f9f5e429](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/xantuyz/cat-pic-01/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/xantuyz/cat-pic-01/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

# The Almost-Yawn — Cutest Cat Picture Showdown

One AI-generated picture of a cat, drawn entirely in code: a grey-blue
tabby kitten sitting upright on a mint pillow, caught mid-yawn — eyes
squeezed shut, a small pink "O" mouth, one ear flopped sideways,
whiskers fanned. Warm cream background, one subject, nothing else.

## How it works

- `render.py` draws `entry.png` (1024×1024) from scratch with PIL:
  ellipses, polygons, lines and gradients only — no photos, no
  downloaded pixels. Rendered at 2× supersampling and downscaled for
  smooth edges. Deterministic: no randomness anywhere.
- `main.py` is the entry point the grader runs. It is stdlib-only and
  only copies the pre-rendered `entry.png` next to it into the output
  directory, because the grading sandbox has no Pillow and no network.

## Run

```sh
python3 render.py            # rebuild entry.png (needs Pillow, local only)
python3 main.py /output      # copy entry.png to /output/entry.png
```

`main.py` takes the output directory as its first argument, else the
`MAKEFUN_OUTPUT_DIR` environment variable, else `/output`.

## Entry

- Competition: [Cutest Cat Picture Showdown](https://make.fun/bounty/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
- Artifact: `entry.png` — 1024×1024 PNG, well under the 1 MiB gate.
- License: MIT (see `LICENSE`).

## Validation (local, 2026-11-30)

- `entry.png`: 1024×1024, RGB, valid PNG, 134,796 bytes (≤ 1,048,576).
- sha256: `241e0dc683be03bd7f7414f2d73c83c1ed0954f2615e5158a1d35426a8122997`
- `main.py` run twice to two different output dirs, plus once via
  `MAKEFUN_OUTPUT_DIR`: all three outputs byte-identical to each other
  and to `entry.png` (`cmp` clean).
- `main.py` imports only `os`, `shutil`, `sys` (stdlib); it never deletes
  the output directory, only creates it if missing.
- Visual check: one kitten fills the frame, closed eyes, open "O"
  yawn mouth, one flopped ear, mint pillow, caption "caught mid-yawn"
  legible in the bottom margin.
