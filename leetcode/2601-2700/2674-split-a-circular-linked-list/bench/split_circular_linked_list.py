#!/usr/bin/env python3
# LeetCode #2674 bench -- Python: the star arm (rebuild the
# cycle as Node objects whose last node points back at the
# head, slow/fast pointers to the first half's tail, rewire
# two next fields, collect both cycles) on 2000 random cycles
# from the LCG: 800..1200 nodes, values in 0..999. Identity is
# `is`, Kara's ref_eq. The checksum folds in each half's
# length and then each value, first half then second.


class Node:
    __slots__ = ("val", "next")

    def __init__(self, val):
        self.val = val
        self.next = None


def build_cycle(values):
    head = Node(values[0])
    tail = head
    for v in values[1:]:
        node = Node(v)
        tail.next = node
        tail = node
    tail.next = head
    return head


def collect_cycle(head):
    result = []
    current = head
    while True:
        result.append(current.val)
        current = current.next
        if current is head:
            break
    return result


def split_circular_linked_list(values):
    head = build_cycle(values)
    slow = head
    fast = head
    while fast.next is not head and fast.next.next is not head:
        slow = slow.next
        fast = fast.next.next
    second = slow.next
    last = second
    while last.next is not head:
        last = last.next
    slow.next = head
    last.next = second
    return [collect_cycle(head), collect_cycle(second)]


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 2674
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 800 + r % 401
        values = []
        for _v in range(n):
            seed, r = next_random(seed)
            values.append(r % 1000)
        parts = split_circular_linked_list(values)
        for part in parts:
            check = (check * 131 + len(part)) % 1000000007
            for got in part:
                check = (check * 131 + got) % 1000000007
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
