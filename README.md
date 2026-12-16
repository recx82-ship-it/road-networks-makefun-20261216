# road-networks-makefun-20261216

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/recx82-ship-it/road-networks-makefun-20261216/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/recx82-ship-it/road-networks-makefun-20261216/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Fast multi-source Dijkstra in pure Python for up to 32 weighted directed
road networks: one run per map from all dispatch hubs at once, packed-int
roads and heap entries, and a single C-level integer parse of the whole
input. For each map it writes the reachable-node count and the sum of
shortest distances from the nearest hub.

## Run it

```sh
python3 -P -s main.py
```

Each run reads the single case file `/input/<id>.in` (or
`$MAKEFUN_INPUT_DIR/<id>.in` under the local grader) and writes its
answers to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR/<id>.out`), one
`<reachable> <distance-sum>` line per map. With no input file present it
falls back to reading stdin and printing, so the listing's sample works:

```sh
printf '1\n5 6 2\n0 3\n0 1 4\n1 2 2\n3 2 1\n2 4 5\n0 4 10\n3 1 10\n' | python3 main.py
# 5 11
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
