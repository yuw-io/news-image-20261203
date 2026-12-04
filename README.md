# World News in One Image — Thursday 3 December 2026

Entry program for the make.fun bounty
"Sum up 3 December's world news in one image"
(https://make.fun/bounty/news-image-20261203).

## What it does

`main.py` (Python 3, standard library only) draws a deterministic
1024x1024 PNG summarising world news dated 3 December 2026 and writes
it to `/output/entry.png`. No network, no external files, no
third-party packages. Running it twice produces identical bytes.

## Run

```bash
python3 main.py                          # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
python3 main.py out.png                  # local testing: given path
OUTPUT_PATH=out.png python3 main.py
```

## Content (final — 4 Dec 2026 news sweep complete)

- Stories dated 3 Dec 2026: 41
- Regions covered: 11
- Pictured stories: 14
- Excluded pre-3-Dec items shown in DATE CHECK: 11

Counts are computed from the data in `main.py`. Every story in the image carries a source name and a status label (CONFIRMED / OFFICIAL / REPORTED / CLAIM). Items first reported before 3 Dec 2026 are listed only in the DATE CHECK box and are never counted as 3 Dec stories.

## World map data

The "WHERE IT HAPPENED" map uses land outlines from Natural Earth
(1:110m land polygons, `ne_110m_land`); Natural Earth data is in the
public domain. The polygons were rasterised offline into a
0.25-degree land mask (longitude -180..180, latitude +84..-60),
bit-packed and embedded in `main.py` as data, so the program still
needs no external files or network at runtime. The numbered pins sit
at the true longitude/latitude of each story's location.

## Fonts

Text is rendered from glyph bitmaps rasterised from the Liberation
font family (SIL Open Font License 1.1), embedded in the program as
data. The program itself needs no font files at runtime.

## License

MIT — see LICENSE.
