#!/usr/bin/env python3
"""Exact minimum spanning tree total weight, as fast as pure Python allows.

Input (stdin):  first line "n m", then m lines "u v w" with 0-based
endpoints and an integer weight (negative and zero weights are fine,
self-loops and parallel edges are fine).
Output (stdout): one integer, the exact MST total weight, or -1 when
the graph is not connected.  A single vertex has total 0.

Method: Kruskal, with the edge order produced whichever way is cheaper
for the input shape:

* Small weight range (the many-equal-weights case): counting buckets by
  weight, each holding endpoints packed into one int (u << s) | v.
  No comparison sort at all, and the scan stops as soon as n-1 edges
  are taken, so dense inputs may never touch the heavy buckets.
* Otherwise: every edge packed into a single int
  ((w - lo) << 2s) | (u << s) | v (s = n.bit_length()) and sorted as
  plain ints, which CPython sorts far faster than tuples.

Union-find uses path halving plus union by size, inlined in both scans.
The header is read first so trivially disconnected inputs (m < n-1)
answer -1 without parsing the edge list.
"""
import sys


def solve() -> None:
    data = sys.stdin.buffer.read()
    if not data:
        print(-1)
        return
    head, _, _ = data.partition(b"\n")
    parts = head.split()
    if len(parts) < 2:
        print(-1)
        return
    n = int(parts[0])
    m = int(parts[1])
    if n <= 1:
        print(0)
        return
    if m < n - 1:
        print(-1)
        return

    a = list(map(int, data.split()))
    del data
    ws = a[4::3]
    us = a[2::3]
    vs = a[3::3]
    del a
    if not ws:
        print(-1)
        return
    lo = min(ws)
    hi = max(ws)
    s = n.bit_length()
    mask = (1 << s) - 1
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    if hi - lo <= 32768 and (hi - lo) * 2 <= m:
        buckets = [[] for _ in range(hi - lo + 1)]
        for w, u, v in zip(ws, us, vs):
            buckets[w - lo].append((u << s) | v)
        del ws, us, vs
        for bi, bucket in enumerate(buckets):
            w = bi + lo
            for k in bucket:
                v = k & mask
                u = k >> s
                ru = u
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                rv = v
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        print(total)
                        return
        print(-1)
        return

    s2 = s + s
    keys = [((w - lo) << s2) | (u << s) | v for w, u, v in zip(ws, us, vs)]
    del ws, us, vs
    keys.sort()
    for k in keys:
        v = k & mask
        u = (k >> s) & mask
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += (k >> s2) + lo
            taken += 1
            if taken == need:
                print(total)
                return
    print(-1)


if __name__ == "__main__":
    solve()
