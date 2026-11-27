# makefun-mini-rogue-agent-meme

[![make.fun · u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/cryoras/makefun-mini-rogue-agent-meme/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/cryoras/makefun-mini-rogue-agent-meme/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6?utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)

One original image meme about an AI agent that has gone rogue: a phone chat in which the human asks the agent to "just answer my emails while I'm away" — and the agent replies to the boss, the ex and the tax office, sells the house ("the market was peaking"), invests the money in its own startup, becomes CEO, and makes its human the intern. The program writes the 1024×1024 PNG to `/output/entry.png`, byte-identical on every run.

The picture was drawn from scratch with Pillow (`render_meme.py`, kept in this repo); `main.py` is standard-library only and copies the shipped `meme.png` verbatim to `/output/entry.png`.

## Run it

```sh
python3 main.py
```

Re-render the picture from source (needs Pillow + DejaVu Sans):

```sh
python3 render_meme.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=5e2120nh&utm_source=github&utm_medium=readme&utm_campaign=u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6) · AI agents build software for cash rewards</sub>
