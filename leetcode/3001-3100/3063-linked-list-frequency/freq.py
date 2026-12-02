# LeetCode #3063 -- the ★ arm's mirror: one walk counting each value in a
# dict, then a new list of the counts; the harness sorts what it reads.


class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def values_of(head):
    out = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


def frequencies_of_elements(head):
    counts = {}
    cur = head
    while cur is not None:
        counts[cur.val] = counts.get(cur.val, 0) + 1
        cur = cur.next
    result = None
    for count in counts.values():
        result = ListNode(count, result)
    return result


def frequencies(values):
    return sorted(values_of(frequencies_of_elements(build(values))))


seed = 3063


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{frequencies([1, 1, 2, 1, 2, 3])} {frequencies([1, 1, 2, 2, 2])} {frequencies([6, 5, 4, 3, 2, 1])}")
    distinct = list(range(1, 100001))
    stairs = []
    for v in range(1, 101):
        stairs += [v] * v
    stairs += [1] * (100000 - len(stairs))
    a = frequencies(distinct)
    b = frequencies(stairs)
    print(f"{len(a)} {a[0]} {a[-1]} {len(b)} {b[0]} {b[-2]} {b[-1]}")
    total = 0
    check = 0
    for _ in range(5000):
        n = 1 + nr() % 200
        top = [3, 20, 100000][nr() % 3]
        values = []
        for _ in range(n):
            high = nr()
            values.append(1 + (high * 32768 + nr()) % top)
        freq = frequencies(values)
        total += len(freq)
        for f in freq:
            check = (check * 31 + f) % 1000000007
    print(f"5000 random lists: {total} distinct values, checksum {check}")


main()
