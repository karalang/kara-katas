#!/usr/bin/env python3
# LeetCode #2674: Split a Circular Linked List --
# Python mirror of the star arm: rebuild the statement's
# circular list as Node objects whose last node points back at
# the head, find the first half's tail with slow/fast pointers
# (identity is `is`, Kara's ref_eq), rewire exactly two next
# fields, and collect each resulting cycle by walking until
# identity closes it.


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


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def show_split(parts):
    return f"[{show(parts[0])}, {show(parts[1])}]"


def fold_check(check, parts):
    c = check
    for part in parts:
        c = (c * 131 + len(part)) % 1000000007
        for got in part:
            c = (c * 131 + got) % 1000000007
    return c


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        show_split(split_circular_linked_list([1, 5, 7])),
        show_split(split_circular_linked_list([2, 6, 1, 5])),
        show_split(split_circular_linked_list([1, 2])),
        show_split(split_circular_linked_list([0, 0, 0])),
        show_split(split_circular_linked_list([10, 20, 30, 40, 50])),
        show_split(split_circular_linked_list([1000000000, 0])),
    ]
    print(" ".join(shown))
    # the big line: one cycle of 10000 values (i % 1000) + 1 for
    # i in 1..10000, split into two halves of 5000.
    big = [i % 1000 + 1 for i in range(1, 10001)]
    parts = split_circular_linked_list(big)
    total = sum(parts[0]) + sum(parts[1])
    print(f"big case: {len(parts[0])} + {len(parts[1])} nodes, "
          f"sum {total}, checksum {fold_check(0, parts)}")
    # 2000 random cycles: 2..21 nodes, values in 0..999999.
    seed = 2674
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 20
        values = []
        for _v in range(n):
            seed, r = next_random(seed)
            values.append(r % 1000000)
        check = fold_check(check, split_circular_linked_list(values))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
