# LeetCode #3217 -- the splice arm in Python, mirrored line for line.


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


def kept(nums, values):
    return values_of(modified_list(nums, build(values)))


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{show(kept([1, 2, 3], [1, 2, 3, 4, 5]))} {show(kept([1], [1, 2, 1, 2, 1, 2]))} {show(kept([5], [1, 2, 3, 4]))}")
    print(f"{show(kept([7, 8], [7, 7, 8, 3, 8, 4]))} {show(kept([1, 2, 3], [3, 2, 1, 9]))}")
    everything = list(range(1, 100001))
    evens = [2 * i for i in range(1, 50001)]
    halved = kept(evens, everything)
    but_last = list(range(1, 100000))
    last = kept(but_last, everything)
    print(f"[{len(halved)}, {sum(halved)}, {len(last)}, {last[0]}]")
    seed = [3217]
    total = 0
    check = 0
    for t in range(3000):
        n = 1 + next_random(seed) % 50
        top = [2, 10, 30000][t % 3]
        values = [1 + next_random(seed) % top for _ in range(n)]
        m = 1 + next_random(seed) % 20
        nums = [v for v in (1 + next_random(seed) % top for _ in range(m)) if v != values[0]]
        nums = sorted(set(nums))
        if not nums:
            nums.append(top + 1)
        left = kept(nums, values)
        total += len(left)
        a = len(left)
        for v in left:
            a = (a * 7 + v) % 1000000007
        check = (check * 31 + a) % 1000000007
    print(f"3000 random lists: kept sum {total}, checksum {check}")


main()
