# LeetCode #2935: Maximum Strong Pair XOR II -- mirror of xor.kara (★):
# the numbers sorted, a binary trie over 20 bits with a count at every
# node holds the window of those at least half the current one.
BITS = 20


def maximum_strong_pair_xor(nums):
    s = sorted(nums)
    child = [[0, 0]]
    count = [0]
    best = 0
    left = 0
    for v in s:
        node = 0
        for b in range(BITS - 1, -1, -1):
            bit = (v >> b) & 1
            if child[node][bit] == 0:
                child.append([0, 0])
                count.append(0)
                child[node][bit] = len(child) - 1
            node = child[node][bit]
            count[node] += 1
        while 2 * s[left] < v:
            node = 0
            u = s[left]
            for b in range(BITS - 1, -1, -1):
                node = child[node][(u >> b) & 1]
                count[node] -= 1
            left += 1
        node = 0
        got = 0
        for b in range(BITS - 1, -1, -1):
            want = 1 - ((v >> b) & 1)
            nxt = child[node][want]
            if nxt != 0 and count[nxt] > 0:
                got |= 1 << b
                node = nxt
            else:
                node = child[node][1 - want]
        best = max(best, got)
    return best


seed = 2935


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(top):
    a = next_random()
    b = next_random()
    return 1 + (a * 32768 + b) % top


def main():
    print(f"{maximum_strong_pair_xor([1, 2, 3, 4, 5])} {maximum_strong_pair_xor([10, 100])} {maximum_strong_pair_xor([500, 520, 2500, 3000])}")
    rising = list(range(1, 50001))
    wide = [draw(1048575) for _ in range(50000)]
    print(f"{maximum_strong_pair_xor(rising)} {maximum_strong_pair_xor(wide)}")
    check = 0
    for c in range(2003):
        n = 1 + next_random() % 300 if c < 2000 else 50000
        top = [15, 1023, 1048575][next_random() % 3]
        nums = [draw(top) for _ in range(n)]
        check = (check * 31 + maximum_strong_pair_xor(nums)) % 1000000007
    print(f"2003 random arrays: checksum {check}")


main()
