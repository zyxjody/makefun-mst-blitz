"""Exact minimum-spanning-tree total for one graph.

Reads the single case file in /input and writes the answer to the
matching file in /output.  With no /input directory (local runs) it
reads standard input and prints the answer instead.

The input format is fixed plain decimal integers separated by single
spaces and line feeds, so the whole file is turned into a JSON array
of numbers (separators become commas) and parsed by the standard
library's C scanner, which is much faster than splitting the file
into tokens and converting each one.  Edges are then ordered by an
index sort keyed on the weight array, and Kruskal's algorithm with a
path-halving union-find (union by size) picks the tree.  A dense
graph on few vertices takes a different path: sorting tens of
thousands of edges to accept a few hundred is wasteful, and Kruskal
may still scan nearly all of them when one vertex only joins through
the heaviest edges, so those cases build a cheapest-edge matrix and
run Prim's algorithm in O(n^2) with no sort and no heap.  Weights may
reach 2**62 - 1 and the total may pass 2**63, so everything stays in
exact Python integers.
"""

import os
import sys
from json import loads

_SEPARATORS = bytes.maketrans(b" \n", b",,")


def solve(data):
    """Return the MST total weight, or -1 when disconnected."""
    head = data[: data.find(b"\n")].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    numbers = loads(b"[" + data.translate(_SEPARATORS).rstrip(b",") + b"]")
    us = numbers[2::3]
    vs = numbers[3::3]
    ws = numbers[4::3]

    if n <= 700 and m > 20000 and 8 * m > n * n:
        return _dense_prim(n, us, vs, ws)

    order = sorted(range(m), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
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
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def _dense_prim(n, us, vs, ws):
    """Prim's algorithm over a cheapest-edge matrix, for dense graphs."""
    infinity = 1 << 62  # above every legal weight
    matrix = [[infinity] * n for _ in range(n)]
    for u, v, w in zip(us, vs, ws):
        if w < matrix[u][v]:
            matrix[u][v] = w
            matrix[v][u] = w
    dist = matrix[0][:]
    dist[0] = 0
    seen = bytearray(n)
    seen[0] = 1
    total = 0
    for _ in range(n - 1):
        u = -1
        best = infinity
        for i, d in enumerate(dist):
            if not seen[i] and d < best:
                best = d
                u = i
        if u < 0:
            return -1
        seen[u] = 1
        total += best
        row = matrix[u]
        for i in range(n):
            if not seen[i] and row[i] < dist[i]:
                dist[i] = row[i]
    return total


def main():
    if os.path.isdir("/input"):
        name = os.listdir("/input")[0]
        with open("/input/" + name, "rb") as handle:
            data = handle.read()
        answer = solve(data)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + out_name, "w") as handle:
            handle.write(str(answer) + "\n")
    else:
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")


if __name__ == "__main__":
    main()
