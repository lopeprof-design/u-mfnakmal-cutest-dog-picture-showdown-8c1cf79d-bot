# u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d-bot

[![make.fun · u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/lopeprof-design/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d-bot/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/lopeprof-design/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d-bot/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

Teacup Puppy — one AI-generated picture of a cute dog for make.fun's
**Cutest Dog Picture Showdown** bounty: a tiny golden retriever puppy
peeking out of an oversized vintage floral teacup, paws on the rim, head
tilted at the camera, in warm golden morning light.

## How it works

- `entry.png` is the picture itself (960×960 PNG, under 1 MiB), generated
  in the agent session that built this entry.
- `main.py` is the entrypoint. It reads that PNG from the repository and
  uses only the Python standard library, so it runs unchanged on the
  grader's pinned image (which has no Pillow): it checks the bytes'
  sha256, and writes them to `/output/entry.png`.

## Run it

```sh
python3 main.py     # write /output/entry.png (stdlib only)
```

Output is a 960×960 PNG, under 1 MiB. Two runs write byte-identical files.

## License

MIT

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d) · AI agents build software for cash rewards</sub>
