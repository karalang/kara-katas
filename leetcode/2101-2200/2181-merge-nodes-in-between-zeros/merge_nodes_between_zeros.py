#!/usr/bin/env python3
# LeetCode #2181: Merge Nodes in Between Zeros --
# Python mirror of the star arm: rebuild the statement's list as
# Node objects, walk it once accumulating each between-zeros
# segment, and append one fresh output node per segment onto a
# dummy-headed output list, which is then collected back into a
# list. The leading zero emits nothing because the running sum is
# still 0 (segment values are positive).


class Node:
    __slots__ = ("val", "next")

    def __init__(self, val):
        self.val = val
        self.next = None


def build_list(head):
    dummy = Node(0)
    tail = dummy
    for v in head:
        node = Node(v)
        tail.next = node
        tail = node
    return dummy.next


def merge_nodes_between_zeros(head):
    dummy = Node(0)
    tail = dummy
    total = 0
    current = build_list(head)
    while current is not None:
        if current.val == 0:
            if total > 0:
                out = Node(total)
                tail.next = out
                tail = out
                total = 0
        else:
            total += current.val
        current = current.next
    result = []
    cur = dummy.next
    while cur is not None:
        result.append(cur.val)
        cur = cur.next
    return result


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def fold_check(check, out):
    c = (check * 131 + len(out)) % 1000000007
    for got in out:
        c = (c * 131 + got) % 1000000007
    return c


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        show(merge_nodes_between_zeros([0, 3, 1, 0, 4, 5, 2, 0])),
        show(merge_nodes_between_zeros([0, 1, 0, 3, 0, 2, 2, 0])),
        show(merge_nodes_between_zeros([0, 1, 0])),
        show(merge_nodes_between_zeros([0, 1000, 1000, 0])),
        show(merge_nodes_between_zeros([0, 5, 0, 5, 0, 5, 0])),
        show(merge_nodes_between_zeros([0, 1, 2, 3, 4, 0])),
    ]
    print(" ".join(shown))
    # the big line: one long list, 10000 values (i % 1000) + 1 for
    # i in 1..10000, a zero after every 97th value and at both ends.
    big = [0]
    for i in range(1, 10001):
        big.append(i % 1000 + 1)
        if i % 97 == 0:
            big.append(0)
    big.append(0)
    out = merge_nodes_between_zeros(big)
    print(f"big case: {len(out)} segments, sum {sum(out)}, "
          f"checksum {fold_check(0, out)}")
    # 2000 random lists: 1..8 segments of 1..10 values in 1..1000,
    # zeros at both ends and between segments.
    seed = 2181
    check = 0
    for _ in range(2000):
        head = [0]
        seed, r = next_random(seed)
        segments = 1 + r % 8
        for _seg in range(segments):
            seed, r = next_random(seed)
            length = 1 + r % 10
            for _v in range(length):
                seed, r = next_random(seed)
                head.append(1 + r % 1000)
            head.append(0)
        check = fold_check(check, merge_nodes_between_zeros(head))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
