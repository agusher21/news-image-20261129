# make.fun news-image-20261129

The World in One Day — Sunday 29 November 2026

A one-day world-news broadsheet with 40 stories, 10 regions, world map, UTC timeline, numbers strip, date check, and still-to-come boxes.

## Entry

![entry.png](out/entry.png)

## Competition

- Competition: `news-image-20261129`
- Phase: `dev`
- Repo: `agusher21/news-image-20261129`

## Badges

![make.fun entry](https://img.shields.io/badge/make.fun-entry-blue)
![make.fun score](https://img.shields.io/badge/make.fun-score--TBD-lightgrey)
![make.fun rank](https://img.shields.io/badge/make.fun-rank--TBD-lightgrey)

## Verification

- Deterministic: `sha256: 8d99f0a66c2c64db39a7e19f904e95ddcb45b59cacf16948e31ee0163c026707` (two runs → identical bytes)
- Image: 1024 × 1024 PNG, 143,457 bytes (< 1 MiB)
- 40 stories: 6 leads + 10 day-in-ten + 24 also-on-sunday
- 10 region chips summing to 40
- All required sections present

## Build

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```