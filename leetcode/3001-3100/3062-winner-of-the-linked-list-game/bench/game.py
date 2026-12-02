# LeetCode #3062 -- the bench twin of game.py.


class ListNode:
    __slots__ = ("val", "next")

    def __init__(self, val, next=None):
        self.val = val
        self.next = next


def game_result(head):
    even = odd = 0
    cur = head
    while cur is not None:
        second = cur.next
        if cur.val > second.val:
            even += 1
        else:
            odd += 1
        cur = second.next
    if even > odd:
        return "Even"
    if odd > even:
        return "Odd"
    return "Tie"


seed = 3062


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, pairs, rounds = 10000, 50, 150
    lists = []
    for _ in range(count):
        values = []
        for _ in range(pairs):
            values.append(2 + 2 * (nr() % 50))
            values.append(1 + 2 * (nr() % 50))
        head = None
        for v in reversed(values):
            head = ListNode(v, head)
        lists.append(head)
    check = 0
    for rnd in range(rounds):
        for head in lists:
            result = game_result(head)
            k = 1 if result == "Even" else 2 if result == "Odd" else 3
            check = (check * 31 + k + rnd) % 1000000007
    print(f"{count} lists of {2 * pairs} nodes, {rounds} rounds: checksum {check}")


main()
