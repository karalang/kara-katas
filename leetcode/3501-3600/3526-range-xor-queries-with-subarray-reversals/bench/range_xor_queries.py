#!/usr/bin/env python3
# LeetCode #3526 bench -- Python: the
# star arm (implicit treap with lazy
# reversal) on 10 cases of n = 20000
# elements and q = 20000 queries from
# the LCG (seed 3526). Values are
# (r * 32749) % 1000000000; each query
# draws type, two positions and a
# value. Generation is inside the
# timed region. The checksum folds in
# each recorded answer.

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


def main():
    seed = 3526
    check = 0
    for _case in range(10):
        nums = []
        for _i in range(20000):
            seed, r = next_random(seed)
            nums.append((r * 32749) % 1000000000)
        queries = []
        for _i in range(20000):
            seed, r = next_random(seed)
            t = 1 + r % 3
            seed, x = next_random(seed)
            seed, y = next_random(seed)
            seed, v = next_random(seed)
            if t == 1:
                queries.append(
                    [1, x % 20000,
                     (v * 32749) % 1000000000])
            else:
                lo, hi = x % 20000, y % 20000
                if lo > hi:
                    lo, hi = hi, lo
                queries.append([t, lo, hi])
        for x in get_results(nums, queries):
            check = (check * 131 + x) % 1000000007
    print(f"10 cases: checksum {check}")


if __name__ == "__main__":
    main()
