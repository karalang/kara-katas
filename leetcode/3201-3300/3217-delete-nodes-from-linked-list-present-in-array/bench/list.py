# Mirror of list.kara (the ★ arm) and its bench.


class ListNode:
    def __init__(self, val, next):
        self.val = val
        self.next = next


def build(values):
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def values_of(head):
    out = []
    cur = head
    while cur is not None:
        out.append(cur.val)
        cur = cur.next
    return out


def modified_list(nums, head):
    banned = set(nums)
    dummy = ListNode(0, head)
    prev = dummy
    while prev.next is not None:
        node = prev.next
        if node.val in banned:
            prev.next = node.next
        else:
            prev = node
    return dummy.next


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3217]
    values = [1 + next_random(seed) % 30000 for _ in range(100000)]
    nums = [1 + next_random(seed) % 30000 for _ in range(20000)]
    total = 0
    check = 0
    for r in range(120):
        left = values_of(modified_list(nums, build(values)))
        total += len(left)
        check = (check * 31 + left[r % len(left)]) % 1000000007
    print(f"100000 nodes, 20000 values to delete, 120 rounds: kept sum {total}, checksum {check}")


main()
