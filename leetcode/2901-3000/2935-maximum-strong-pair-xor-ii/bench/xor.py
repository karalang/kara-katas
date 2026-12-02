# LeetCode #2935 bench -- mirror of xor.kara: the sorted numbers' window
# held in a 20-bit binary trie with counts.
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


def main():
    count, rounds = 40, 2
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(50000):
            a = next_random()
            b = next_random()
            nums.append(1 + (a * 32768 + b) % 1048575)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + maximum_strong_pair_xor(nums) + rnd) % 1000000007
    print(f"{count} arrays of 50000, {rounds} rounds: checksum {check}")


main()
