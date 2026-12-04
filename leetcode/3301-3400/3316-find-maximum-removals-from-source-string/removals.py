# LeetCode #3316 -- Python mirror of removals.kara: one row over the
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


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [
        ("abbaa", "aba", [0, 1, 2]),
        ("bcda", "d", [0, 3]),
        ("dda", "dda", [0, 1, 2]),
        ("yeyeykyded", "yeyyd", [0, 2, 3, 4]),
        ("ab", "ab", [0, 1]),
    ]
    print(show([max_removals(*e) for e in examples]))
    seed = [3316]
    big = []
    for m, letters, percent in [(1000, 26, 100), (1, 26, 100), (3000, 26, 100), (1500, 2, 50)]:
        big.append(max_removals(*case_of(3000, m, letters, percent, seed)))
    print(show(big))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        m = 1 + next_random(seed) % n
        answer = max_removals(*case_of(n, m, 3, 50, seed))
        total += answer
        check = (check * 31 + answer + 1) % 1000000007
    print(f"2000 random cases: sum {total}, checksum {check}")


main()
