#!/usr/bin/env python3
# LeetCode #2307: Check for Contradictions in Equations --
# Python mirror of the star arm: weighted union-find. parent[x]
# and weight[x] = x / parent[x] encode the ratio to the root, so
# find(x) returns (root, x / root) with path compression. For an
# equation a / b = v: if a and b already share a root, the implied
# ratio must match v within a relative 1e-5, else contradiction;
# if not, a's root is hung under b's root with the weight that
# makes the equation hold.


def check_contradictions(equations, values):
    ids = {}
    parent = []
    weight = []

    def find(x):
        path = []
        cur = x
        while parent[cur] != cur:
            path.append(cur)
            cur = parent[cur]
        root = cur
        total = 1.0
        for node in path:
            total *= weight[node]
        prefix = 1.0
        for node in path:
            w = weight[node]
            weight[node] = total / prefix
            prefix *= w
            parent[node] = root
        return root, total

    for (a_name, b_name), v in zip(equations, values):
        for name in (a_name, b_name):
            if name not in ids:
                ids[name] = len(parent)
                parent.append(len(parent))
                weight.append(1.0)
        root_a, pot_a = find(ids[a_name])
        root_b, pot_b = find(ids[b_name])
        if root_a == root_b:
            if abs((pot_a / pot_b) / v - 1.0) > 0.00001:
                return True
        else:
            parent[root_a] = root_b
            weight[root_a] = v * pot_b / pot_a
    return False


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    # one random case: 2..9 variables named v0..v8, 0..15 equations
    # between random (possibly equal) variables, each value drawn
    # from powers of two so every implied ratio is exact
    table = [0.25, 0.5, 1.0, 2.0, 4.0]
    seed, r = next_random(seed)
    n = 2 + r % 8
    seed, r = next_random(seed)
    m = r % 16
    equations = []
    values = []
    for _ in range(m):
        seed, r = next_random(seed)
        a = r % n
        seed, r = next_random(seed)
        b = r % n
        equations.append((f"v{a}", f"v{b}"))
        seed, r = next_random(seed)
        values.append(table[r % 5])
    return seed, equations, values


def main():
    shown = [
        check_contradictions([("a", "b"), ("b", "c"), ("a", "c")], [3.0, 0.5, 1.5]),
        check_contradictions([("le", "et"), ("le", "code"), ("code", "et")], [2.0, 5.0, 0.5]),
        check_contradictions([("a", "b"), ("b", "a")], [2.0, 0.5]),
        check_contradictions([("a", "b"), ("b", "a")], [2.0, 0.25]),
        check_contradictions([("a", "a")], [1.0]),
        check_contradictions([("a", "a")], [2.0]),
        check_contradictions([], []),
        check_contradictions([("a", "b"), ("c", "d")], [2.0, 3.0]),
        check_contradictions([("a", "b"), ("b", "c"), ("c", "a")], [2.0, 3.0, 0.1666667]),
        check_contradictions([("a", "b"), ("b", "c"), ("c", "a")], [2.0, 3.0, 0.17]),
        check_contradictions([("x", "y")], [0.001]),
        check_contradictions([("a", "b"), ("a", "b")], [2.0, 2.001]),
    ]
    print(" ".join(str(int(b)) for b in shown))
    # the big line: chains v0/v1/.../v(n-1) with values in
    # {0.5, 1, 2} rotating by shift, closed by the exact reciprocal
    # of the chain product -- doubled on odd shifts, which forces a
    # contradiction. n in 2..10, shift in 0..49: 450 combos, half
    # contradictory by construction
    check = 0
    found = 0
    for n in range(2, 11):
        for shift in range(50):
            equations = []
            values = []
            product = 1.0
            for i in range(n - 1):
                e = (i + shift) % 3
                v = 0.5 if e == 0 else 1.0 if e == 1 else 2.0
                equations.append((f"v{i}", f"v{i + 1}"))
                values.append(v)
                product *= v
            closing = 1.0 / product
            if shift % 2 == 1:
                closing *= 2.0
            equations.append((f"v{n - 1}", "v0"))
            values.append(closing)
            got = int(check_contradictions(equations, values))
            found += got
            check = (check * 131 + got) % 1000000007
    print(f"big sweep: 450 combos, {found} contradictions, checksum {check}")
    seed = 2307
    check = 0
    found = 0
    for _ in range(2000):
        seed, equations, values = random_case(seed)
        got = int(check_contradictions(equations, values))
        found += got
        check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: {found} contradictions, checksum {check}")


if __name__ == "__main__":
    main()
