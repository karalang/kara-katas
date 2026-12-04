# LeetCode #3316 -- the bench, in Python, the same as removals.kara: one row over the
# pattern, best[j] the most targets removed from the letters read so far
# while they still hold the first j letters of the pattern; a letter is
# skipped, and removed if it is a target, or used for the next letter of
# the pattern, j running down.


def max_removals(source, pattern, targets):
    s = source.encode()
    p = pattern.encode()
    n = len(s)
    m = len(p)
    target = [False] * n
    for i in targets:
        target[i] = True
    none = -1
    best = [none] * (m + 1)
    best[0] = 0
    for i in range(n):
        gain = 1 if target[i] else 0
        for j in range(m, -1, -1):
            value = none
            if best[j] != none:
                value = best[j] + gain
            if j > 0 and s[i] == p[j - 1] and best[j - 1] != none:
                value = max(value, best[j - 1])
            best[j] = value
    return best[m]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def case_of(n, m, letters, percent, seed):
    source = "".join(chr(ord("a") + next_random(seed) % letters) for _ in range(n))
    kept = [False] * n
    chosen = 0
    while chosen < m:
        i = next_random(seed) % n
        if not kept[i]:
            kept[i] = True
            chosen += 1
    pattern = "".join(source[i] for i in range(n) if kept[i])
    targets = [i for i in range(n) if next_random(seed) % 100 < percent]
    return source, pattern, targets


def main():
    # 30 sources of 3000 letters, the constraints' most, from the first 4,
    # each with a pattern of 400 of its letters and each place a target
    # with chance 1 in 2, all drawn before any is answered
    seed = [3316]
    cases = [case_of(3000, 400, 4, 50, seed) for _ in range(30)]
    total = 0
    check = 0
    for source, pattern, targets in cases:
        answer = max_removals(source, pattern, targets)
        total += answer
        check = (check * 31 + answer + 1) % 1000000007
    print(f"{len(cases)} sources of 3000 letters: sum {total}, checksum {check}")


main()
