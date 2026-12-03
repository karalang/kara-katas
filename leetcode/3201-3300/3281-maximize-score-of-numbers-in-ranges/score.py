# LeetCode #3281 -- mirror of score.kara: binary search on the score,
# each gap checked by the greedy that puts each number as low as it may
# among the sorted starts.


def fits(start, d, gap):
    last = start[0]
    for i in range(1, len(start)):
        here = max(start[i], last + gap)
        if here > start[i] + d:
            return False
        last = here
    return True


def max_possible_score(start, d):
    s = sorted(start)
    n = len(s)
    low = 0
    high = (s[n - 1] + d - s[0]) // (n - 1)
    while low < high:
        middle = (low + high + 1) // 2
        if fits(s, d, middle):
            low = middle
        else:
            high = middle - 1
    return low


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    cases = [([6, 0, 3], 2), ([2, 6, 13, 13], 5), ([4, 4, 4], 0), ([4, 4, 4], 10), ([0, 1000000000], 1000000000)]
    print("[" + ", ".join(str(max_possible_score(s, d)) for s, d in cases) + "]")
    seed = 3281
    big = []
    for _ in range(100000):
        a = next_random()
        big.append(a * 32768 + next_random())
    print(f"{max_possible_score(big, 0)} {max_possible_score(big, 1000000000)} {max_possible_score(big, 12345)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random() % 9
        start = [next_random() % 21 for _ in range(n)]
        d = next_random() % 11
        score = max_possible_score(start, d)
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"2000 random arrays: score sum {total}, checksum {check}")


main()
