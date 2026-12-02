# LeetCode #3062 -- the ★ arm's mirror: one walk two nodes at a time,
# a point to the higher of each pair.


class ListNode:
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


def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def winner(values):
    return game_result(build(values))


seed = 3062


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{winner([2, 1])} {winner([2, 5, 4, 7, 20, 5])} {winner([4, 5, 2, 1])}")
    odd_ahead = [(2 if i < 52 else 100) if i % 2 == 0 else 51 for i in range(100)]
    even_ahead = [100 if i % 2 == 0 else 99 for i in range(100)]
    print(f"{winner(odd_ahead)} {winner(even_ahead)}")
    tally = [0, 0, 0]
    check = 0
    for _ in range(20000):
        pairs = 1 + nr() % 50
        top = [10, 100][nr() % 2]
        values = []
        for _ in range(pairs):
            values.append(2 + 2 * (nr() % (top // 2)))
            values.append(1 + 2 * (nr() % (top // 2)))
        result = winner(values)
        k = 0 if result == "Even" else 1 if result == "Odd" else 2
        tally[k] += 1
        check = (check * 31 + k * 100 + pairs) % 1000000007
    print(f"20000 random lists: Even {tally[0]}, Odd {tally[1]}, Tie {tally[2]}, checksum {check}")


main()
