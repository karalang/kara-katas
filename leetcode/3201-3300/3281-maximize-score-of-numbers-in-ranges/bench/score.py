# LeetCode #3281 -- the bench, in Python, the same as score.kara: binary
# search on the score, each gap checked by the greedy that puts each
# number as low as it may among the sorted starts.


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 20 arrays of 100000 starts below 2^30, the constraints' most,
    # each with a d below 2^30, all drawn before any is answered
    seed = [3281]
    cases = []
    for _ in range(20):
        start = []
        for _ in range(100000):
            a = next_random(seed)
            start.append(a * 32768 + next_random(seed))
        a = next_random(seed)
        cases.append((start, a * 32768 + next_random(seed)))
    total = 0
    check = 0
    for start, d in cases:
        score = max_possible_score(start, d)
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"20 arrays of 100000 starts: score sum {total}, checksum {check}")


main()
