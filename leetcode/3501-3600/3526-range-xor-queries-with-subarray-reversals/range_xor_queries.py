#!/usr/bin/env python3
# LeetCode #3526: Range XOR Queries
# with Subarray Reversals -- Python
# mirror of the star arm: an implicit
# treap keyed by position with lazy
# reversal. Each node stores its
# subtree size and subtree XOR;
# split/merge isolate a range as its
# own treap, whose stored XOR answers
# a type 2 query and whose root flag
# toggles for a type 3 reversal.
# Priorities are the same deterministic
# multiplicative hash of the index as
# in the Kara arm.

import sys

sys.setrecursionlimit(1000000)


class Node:
    __slots__ = ("val", "prio", "sz",
                 "xorsum", "rev",
                 "left", "right")

    def __init__(self, val, prio):
        self.val = val
        self.prio = prio
        self.sz = 1
        self.xorsum = val
        self.rev = False
        self.left = None
        self.right = None


def get_sz(t):
    return t.sz if t is not None else 0


def get_xor(t):
    return t.xorsum if t is not None else 0


def upd(t):
    t.sz = 1 + get_sz(t.left) + get_sz(t.right)
    t.xorsum = (get_xor(t.left) ^ t.val
                ^ get_xor(t.right))


def push(t):
    if t.rev:
        t.left, t.right = t.right, t.left
        if t.left is not None:
            t.left.rev = not t.left.rev
        if t.right is not None:
            t.right.rev = not t.right.rev
        t.rev = False


def split(t, k):
    # (first k elements, the rest)
    if t is None:
        return None, None
    push(t)
    if get_sz(t.left) >= k:
        left, right = split(t.left, k)
        t.left = right
        upd(t)
        return left, t
    left, right = split(
        t.right, k - get_sz(t.left) - 1)
    t.right = left
    upd(t)
    return t, right


def merge(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if a.prio < b.prio:
        push(a)
        a.right = merge(a.right, b)
        upd(a)
        return a
    push(b)
    b.left = merge(a, b.left)
    upd(b)
    return b


def get_results(nums, queries):
    root = None
    for i, val in enumerate(nums):
        root = merge(root, Node(
            val,
            ((i + 1) * 2654435761) % 2147483647))
    ans = []
    for q in queries:
        if q[0] == 1:
            a, bc = split(root, q[1])
            b, c = split(bc, 1)
            if b is not None:
                b.val = q[2]
                upd(b)
            root = merge(a, merge(b, c))
        elif q[0] == 2:
            a, bc = split(root, q[1])
            b, c = split(bc, q[2] - q[1] + 1)
            ans.append(get_xor(b))
            root = merge(a, merge(b, c))
        else:
            a, bc = split(root, q[1])
            b, c = split(bc, q[2] - q[1] + 1)
            if b is not None:
                b.rev = not b.rev
            root = merge(a, merge(b, c))
    return ans


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_query(seed, n, vmod):
    seed, r = next_random(seed)
    t = 1 + r % 3
    seed, x = next_random(seed)
    seed, y = next_random(seed)
    seed, v = next_random(seed)
    if t == 1:
        return seed, [1, x % n, v % vmod]
    lo, hi = x % n, y % n
    if lo > hi:
        lo, hi = hi, lo
    return seed, [t, lo, hi]


def random_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 12
    nums = []
    for _i in range(n):
        seed, r = next_random(seed)
        nums.append(r % 16)
    seed, r = next_random(seed)
    queries = []
    for _i in range(1 + r % 20):
        seed, q = random_query(seed, n, 16)
        queries.append(q)
    return seed, nums, queries


def big_case():
    seed = 1234567
    nums = []
    for _i in range(64):
        seed, r = next_random(seed)
        nums.append(r % 1000)
    queries = []
    for _i in range(128):
        seed, q = random_query(seed, 64, 1000)
        queries.append(q)
    return nums, queries


def fold_results(check, ans):
    for x in ans:
        check = (check * 131 + x) % 1000000007
    return check


def main():
    cases = [
        ([1, 2, 3, 4, 5],
         [[2, 1, 3], [1, 2, 10],
          [3, 0, 4], [2, 0, 4]]),
        ([7, 8, 9],
         [[1, 0, 3], [2, 0, 2], [3, 1, 2]]),
        ([0],
         [[2, 0, 0], [1, 0, 1000000000],
          [2, 0, 0], [3, 0, 0], [2, 0, 0]]),
        ([5, 5, 5, 5],
         [[2, 0, 3], [2, 0, 2],
          [3, 0, 3], [2, 1, 2]]),
        ([1, 2, 4, 8, 16],
         [[3, 0, 4], [2, 0, 0], [2, 4, 4],
          [1, 0, 0], [2, 0, 4]]),
        ([10, 20, 30, 40],
         [[3, 1, 2], [2, 0, 3], [1, 1, 0],
          [2, 1, 1], [2, 0, 0]]),
        ([3, 1, 4], [[1, 0, 9], [3, 0, 2]]),
        ([0, 0, 0],
         [[2, 0, 2], [3, 0, 2], [2, 1, 1]]),
        ([1000000000, 999999999], [[2, 0, 1]]),
        ([1, 2, 3, 4, 5, 6],
         [[3, 0, 5], [3, 1, 4], [2, 0, 5],
          [2, 0, 0], [2, 5, 5]]),
    ]
    shown = []
    for nums, queries in cases:
        ans = get_results(nums, queries)
        shown.append(
            "[" + ",".join(str(x) for x in ans)
            + "]")
    print(" ".join(shown))
    nums, queries = big_case()
    print(f"big case: checksum "
          f"{fold_results(0, get_results(nums, queries))}")
    # 1000 random cases from the LCG
    # (seed 3526), generated as in
    # random_case. The checksum folds in
    # each recorded answer as
    # check = (check * 131 + got)
    # % 1000000007.
    seed = 3526
    check = 0
    for _case in range(1000):
        seed, nums, queries = random_case(seed)
        check = fold_results(
            check, get_results(nums, queries))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
