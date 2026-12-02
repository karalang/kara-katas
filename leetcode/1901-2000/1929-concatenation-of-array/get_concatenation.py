# LeetCode #1929: Concatenation of Array --
# the ★ arm in Python


def get_concatenation(nums):
    ans = list(nums)
    ans.extend(nums)
    return ans


seed = [1929]


def next_random():
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def digest(v):
    h = len(v)
    for x in v:
        h = (h * 1000003 + x) % 1000000007
    return h


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{show(get_concatenation([1, 2, 1]))} {show(get_concatenation([1, 3, 2, 1]))}")
    edges = [[7], [5, 5], [1, 1000], [1, 2, 3, 4, 5]]
    print(" ".join(show(get_concatenation(e)) for e in edges))
    wild = [1 + next_random() % 1000 for _ in range(1000)]
    flat = [1000] * 1000
    down = [1000 - i for i in range(1000)]
    print(f"the most: {digest(get_concatenation(wild))} {digest(get_concatenation(flat))} {digest(get_concatenation(down))}")
    check = 0
    length = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        nums = [1 + next_random() % 1000 for _ in range(n)]
        ans = get_concatenation(nums)
        length += len(ans)
        check = (check * 31 + digest(ans)) % 1000000007
    print(f"3000 random cases: {length} numbers in all, checksum {check}")


main()
