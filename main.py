# Exact minimum spanning tree weight, fastest-solver entry.
#
# Kruskal over an index sort: the three edge columns are sliced out of one
# batch integer parse, and only the edge indices are sorted, keyed by the
# weight column, so no per-edge tuple or packed record is ever built.
# Union-find uses iterative path halving with union by size, and the scan
# stops as soon as the tree holds n - 1 edges; loop edges need no special
# case, since both ends find the same root. On sparse inputs (m < 3n) a
# bytearray sweep over both endpoint columns first proves every vertex is
# touched, so a graph disconnected by an isolated vertex answers -1
# without paying for the sort or the union-find scan. Weights stay exact
# Python integers end to end (0 <= w < 2^62, totals past 2^63 included);
# a graph that never completes its tree answers -1, one vertex answers 0.

import os
from itertools import repeat


def solve(data):
    ints = list(map(int, data.split()))
    n = ints[0]
    if n == 1:
        return 0
    us = ints[2::3]
    vs = ints[3::3]
    ws = ints[4::3]
    m = len(ws)
    if m < n - 1:
        return -1
    if m < 3 * n:
        seen = bytearray(n)
        list(map(seen.__setitem__, us, repeat(1)))
        list(map(seen.__setitem__, vs, repeat(1)))
        if sum(seen) < n:
            return -1
    order = list(range(m))
    order.sort(key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        ru = us[i]
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = vs[i]
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    stem = name[:-3] if name.endswith(".in") else name
    try:
        out = open("/output/" + stem + ".out", "w")
    except FileNotFoundError:
        os.makedirs("/output", exist_ok=True)
        out = open("/output/" + stem + ".out", "w")
    with out:
        out.write(str(answer))


if __name__ == "__main__":
    main()
