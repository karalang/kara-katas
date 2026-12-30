#!/usr/bin/env python3
# LeetCode #3656: Determine if a
# Simple Graph Exists -- Python
# mirror of the star arm. By the
# Erdos-Gallai theorem, the descending
# degree sequence is graphical exactly
# when the sum is even and every
# prefix of the k largest degrees is
# at most k(k - 1) plus what the tail
# can absorb, min(d_j, k) apiece; a
# second pointer from the small end
# maintains that tail sum. A negative
# degree answers False; the empty
# sequence is True. The output is
# byte-identical to the Kara arms.

def simple_graph_exists(degrees):
    n = len(degrees)
    total = 0
    for x in degrees:
        if x < 0:
            return False
        total += x
    if total % 2 != 0:
        return False
    d = sorted(degrees, reverse=True)
    lhs = 0
    suffix1 = total
    suffix2 = 0
    i = n - 1
    for k in range(1, n + 1):
        lhs += d[k - 1]
        suffix1 -= d[k - 1]
        while i >= 0 and d[i] < k:
            suffix2 += d[i]
            i -= 1
        if i - k + 1 > 0:
            rhs = (k * (k - 1)
                   + (i - k + 1) * k + suffix2)
        else:
            rhs = k * (k - 1) + suffix1
        if lhs > rhs:
            return False
    return True


def fold(check, ans):
    return (check * 131
            + (1 if ans else 0)) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(t):
    return [(i * 3 + t * 5 + i * t) % 10
            for i in range(10)]


def random_case(rng):
    n = 1 + rng.next() % 8
    return [rng.next() % (n + 1)
            for _ in range(n)]


def show(ans):
    return "true" if ans else "false"


def main():
    cases = [
        [3, 3, 3, 3],
        [1, 1, 1],
        [2, 2, 2],
        [0],
        [1],
        [0, 0],
        [1, 1],
        [2, 1, 1],
        [3, 2, 2, 1],
        [3, 3, 3, 1],
        [4, 1, 1, 1, 1],
        [4, 4, 1, 1],
        [2, 2, 1, 1],
        [3, 1, 1, 1],
        [5, 5, 5, 5, 5, 5],
        [2, 2, 2, 2, 2, 2],
        [1, 2, 3, 4],
        [4, 3, 2, 1, 0],
        [3, 3, 2, 2],
        [6, 1, 1, 1, 1, 1, 1],
        [0, 1, 1],
        [2, 0, 0],
    ]
    print(" ".join(show(simple_graph_exists(d))
                   for d in cases))
    big = 0
    for t in range(200):
        big = fold(big,
                   simple_graph_exists(
                       big_case(t)))
    print(f"big case: checksum {big}")
    rng = Lcg(3656)
    check = 0
    for _ in range(1000):
        check = fold(check,
                     simple_graph_exists(
                         random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
