# washing-machine-sock-excuse

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![make.fun rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/foraiag/washing-machine-sock-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)
[![make.fun reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf/foraiag/washing-machine-sock-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-washing-b52555bf)

One line, in the washing machine's own voice, excusing the sock it ate:
the black dress sock is hostage in a filter nobody has cleaned since
2019, and the machine wants to be looked inside at last.

`main.py` validates the line against the gate (UTF-8, 1-160 characters,
single line, no wrapping quotes) and writes it to `/output/entry.txt`,
or to `output/entry.txt` when run locally. Pure standard library, no
network. The rejected candidate lines and why this one won are recorded
in comments at the top of `main.py`.

## Run

```sh
python3 main.py
```
