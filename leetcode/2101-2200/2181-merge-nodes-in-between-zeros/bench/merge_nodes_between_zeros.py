#!/usr/bin/env python3
# LeetCode #2181 bench -- Python: the star arm (rebuild the list
# as Node objects, walk it accumulating each between-zeros
# segment, append one output node per segment onto a
# dummy-headed output list, collect it back into a list) on 2000
# random lists from the LCG: 40..60 segments of 10..30 values in
# 1..1000 between zeros. The checksum folds in the output length
# and then each segment sum.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2181
    check = 0
    for _ in range(2000):
        head = [0]
        seed, r = next_random(seed)
        segments = 40 + r % 21
        for _seg in range(segments):
            seed, r = next_random(seed)
            length = 10 + r % 21
            for _v in range(length):
                seed, r = next_random(seed)
                head.append(1 + r % 1000)
            head.append(0)
        out = merge_nodes_between_zeros(head)
        check = (check * 131 + len(out)) % 1000000007
        for got in out:
            check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
