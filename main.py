#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz: a fast Kruskal solver.

Fresh architecture: sort-then-union. Edges are sorted once by weight;
a union-find with path halving and union by size merges them, adding
an edge's weight only when it joins two components. If fewer than
n-1 edges join, the graph is disconnected and the answer is -1.
Reads /input/<id>.in and writes /output/<id>.out in grading; falls
back to stdin/stdout for local checks. Pure stdlib, deterministic.
"""

import os
import sys


def read_case():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        with open("/input/" + names[0], "rb") as fh:
            return fh.read(), names[0]
    return sys.stdin.buffer.read(), None


def write_answer(text, name):
    data = text.encode()
    if name is not None:
        os.makedirs("/output", exist_ok=True)
        out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out, "wb") as fh:
            fh.write(data)
    else:
        sys.stdout.buffer.write(data)


def kruskal(n, edges):
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edges.sort(key=lambda e: e[2])
    total = 0
    taken = 0
    for u, v, w in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == n - 1:
            break
    return total if taken == n - 1 or n <= 1 else -1


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    n, m = nums[0], nums[1]
    if n <= 1:
        return "0\n"
    edges = []
    pos = 2
    for _ in range(m):
        u, v, w = nums[pos], nums[pos + 1], nums[pos + 2]
        pos += 3
        if 0 <= u < n and 0 <= v < n and u != v:
            edges.append((u, v, w))
    return str(kruskal(n, edges)) + "\n"


def main():
    data, name = read_case()
    write_answer(solve(data), name)


if __name__ == "__main__":
    main()
