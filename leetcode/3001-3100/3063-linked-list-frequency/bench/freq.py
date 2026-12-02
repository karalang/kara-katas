# LeetCode #3063 -- the bench twin of freq.kara: a dict of counts, then
# a new list built from them.


class ListNode:
    __slots__ = ("val", "next")

    def __init__(self, val, next=None):
        self.val = val
        self.next = next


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


seed = 3063


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, nodes, rounds = 10000, 100, 20
    lists = []
    for _ in range(count):
        top = [10, 100, 100000][nr() % 3]
        values = [1 + nr() % top for _ in range(nodes)]
        head = None
        for v in reversed(values):
            head = ListNode(v, head)
        lists.append(head)
    check = 0
    for rnd in range(rounds):
        for head in lists:
            total = 0
            cur = frequencies_of_elements(head)
            while cur is not None:
                total += cur.val * cur.val + 1000
                cur = cur.next
            check = (check * 31 + total + rnd) % 1000000007
    print(f"{count} lists of {nodes} nodes, {rounds} rounds: checksum {check}")


main()
