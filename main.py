"""Fastest multi-source shortest paths over up to 32 directed road maps.

Contract (from the kit rules): each run reads the single case file
``/input/<id>.in`` -- or ``$MAKEFUN_INPUT_DIR/<id>.in`` when the local
grader hands the directories over through the environment -- and writes
one ``<reachable> <distance-sum>`` line per map to the matching
``/output/<id>.out``.  Standard input is empty and standard output is
not read by the graders; as a convenience for the listing's sample
check, when no input file exists the program reads stdin and prints.

Speed notes (least CPU wins, 0.75 s cap per case):
  * every integer is parsed in one C-level pass (split + map(int, ...));
  * roads are packed into single ints (target << 20 | weight, since
    weights are <= 10**6 < 2**20) in per-node adjacency lists, and
    self-loops are dropped while building (a non-negative loop can
    never shorten a distance);
  * heap entries are packed ints too (distance << 13 | node, since
    N <= 5000 < 8192), so heap comparisons are plain int compares;
  * the C heap primitives are imported from _heapq directly, skipping
    the compile cost of the heapq Python module on every run;
  * one Dijkstra run per map starts from all hubs at once, stale heap
    entries are skipped, and the reachable count / distance sum are
    accumulated as nodes settle, so no final scan is needed.
"""

import os
import sys
from _heapq import heapify, heappop, heappush

INF = 1 << 62


def solve(data):
    """Return the answer text for one case's input bytes."""
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    idx = 1
    out = []
    append_out = out.append
    for _ in range(nums[0]):
        n = nums[idx]
        m = nums[idx + 1]
        s = nums[idx + 2]
        idx += 3
        hubs = nums[idx:idx + s]
        idx += s

        adj = [[] for _ in range(n)]
        triples = iter(nums[idx:idx + 3 * m])
        idx += 3 * m
        for u, v, w in zip(triples, triples, triples):
            if u != v:
                adj[u].append((v << 20) | w)

        dist = [INF] * n
        # A hub at distance 0 packs to just its own index.
        heap = hubs[:]
        for h in hubs:
            dist[h] = 0
        heapify(heap)

        count = 0
        total = 0
        while heap:
            entry = heappop(heap)
            d = entry >> 13
            u = entry & 8191
            if d != dist[u]:
                continue  # stale entry; a shorter path already settled u
            count += 1
            total += d
            if count == n:
                break
            for packed in adj[u]:
                v = packed >> 20
                nd = d + (packed & 1048575)
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd << 13) | v)
        append_out("%d %d" % (count, total))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        names.sort()
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            answer = solve(fh.read())
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w",
                  encoding="utf-8", newline="\n") as fh:
            fh.write(answer)
    else:
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.write(solve(data))


if __name__ == "__main__":
    main()
