"""Shortest Path Blitz: N M Q, M lines "u v w", Q lines "s t" -> distance or -1.

Stdlib only, Python 3.13. Dijkstra (binary heap, exact ints) once per distinct
source, stopping once every target asked from that source is settled.
"""
import os
import sys
from heapq import heappop, heappush


def solve(data):
    n, m = data[0], data[1]
    e_end = 3 + 3 * m
    K = n  # ids are 0..N-1; heap key and edge entry pack (weight, node) as w*K+v
    adj = [[] for _ in range(n)]
    for u, v, w in zip(data[3:e_end:3], data[4:e_end:3], data[5:e_end:3]):
        adj[u].append(w * K + v)
    ss = data[e_end::2]
    ts = data[e_end + 1::2]

    by_src = {}
    for s, t in zip(ss, ts):
        g = by_src.get(s)
        if g is None:
            by_src[s] = {t}
        else:
            g.add(t)

    INF = 1 << 200  # above any key: max dist ~2.5e16 times K
    best = [INF] * n  # best key per node, reset via `touched` after each source
    ans = {}
    for s, targets in by_src.items():
        remaining = len(targets)
        best[s] = s
        touched = [s]
        heap = [s]
        while heap:
            x = heappop(heap)
            u = x % K
            if x != best[u]:
                continue  # stale entry
            if u in targets:
                ans[s * K + u] = x // K
                remaining -= 1
                if not remaining:
                    break
            base = x - u
            for e in adj[u]:
                k = base + e
                v = k % K
                b = best[v]
                if k < b:
                    if b == INF:
                        touched.append(v)
                    best[v] = k
                    heappush(heap, k)
        for v in touched:
            best[v] = INF

    g = ans.get
    return [str(g(s * K + t, -1)) for s, t in zip(ss, ts)]


def main():
    # Grading is file based: one <id>.in in MAKEFUN_INPUT_DIR (else /input),
    # answers to <id>.out in MAKEFUN_OUTPUT_DIR (else /output).
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in")) if os.path.isdir(in_dir) else []
    if names:
        with open(os.path.join(in_dir, names[0]), "rb") as f:
            raw = f.read()
    else:  # local testing only: no input dir
        raw = sys.stdin.buffer.read()
    data = list(map(int, raw.split()))
    text = "\n".join(solve(data)) + "\n" if len(data) >= 3 else ""
    if names:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, names[0][:-3] + ".out"), "wb") as f:
            f.write(text.encode())
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
