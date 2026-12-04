# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

[![rank](https://make.fun/badge/news-image-20261203/yuw-io/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

[![reward](https://make.fun/badge/news-image-20261203/yuw-io/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image summing up 3 December 2026 world news.

## About this entry

Running the program outputs the finished poster for 3 December 2026:
one 1024×1024 image collecting 41 stories across 11 regions, with a
headline card, pictured story cards, a numbered-pin world map, a UTC
timeline and a briefs column.

The poster itself ships in this repository as `image.png`. `main.py`
(Python 3, standard library only) delivers it as `entry.png` at run
time and verifies the output is a valid 1024×1024 PNG before reporting
success.

## Run it

```sh
python3 main.py
```

The program writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (`/output`
when the variable is unset), which is where the grading sandbox
expects it. To test locally without writing to `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards
