"""Minimum spanning tree solver (Kruskal + union-find), fast pure Python.

Reads the graph from /input/<id>.in (the only file in /input) and writes the
total weight of a minimum spanning tree, or -1 when the graph is not
connected, to /output/<id>.out.

Input format: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). Loops and repeated edges may occur; equal weights are
common. Python's arbitrary-precision ints hold the answer (it can pass
2**63), so no float or 64-bit truncation anywhere.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    # Triples are (u, v, w) at nums[2::3], nums[3::3], nums[4::3]; sort by
    # weight first by building (w, u, v) tuples. Slicing beats indexing
    # in a comprehension by a few ms on 100k edges.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        # Find root of u with path halving.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        # Find root of v with path halving.
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # Union by size.
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    names = os.listdir(INPUT_DIR)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = names[0]
    in_path = os.path.join(INPUT_DIR, in_name)
    with open(in_path, "rb") as f:
        data = f.read()
    answer = solve(data)
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, out_name), "wb") as f:
        f.write(str(answer).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
