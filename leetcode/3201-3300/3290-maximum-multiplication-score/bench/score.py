# LeetCode #3290 -- the bench, in Python, the same as score.kara: best[j]
# is the largest score with the first j values of a matched to indices
# of b seen so far; each b[i] extends every stage by one, the stages
# taken from the last down so that b[i] is used at most once.

NONE = -(2**63) // 2


def max_score(a, b):
    best = [0, NONE, NONE, NONE, NONE]
    for x in b:
        for j in range(3, -1, -1):
            best[j + 1] = max(best[j + 1], best[j] + a[j] * x)
    return best[4]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def value_of(limit):
    high = next_random()
    low = next_random()
    return (high * 32768 + low) % (2 * limit + 1) - limit


def main():
    global seed
    # 45 cases of b with 100000 values, the constraints' most, and a,
    # everything from -10^5 to 10^5, all drawn before any is answered
    seed = 3290
    cases = []
    for _ in range(45):
        a = [value_of(100000) for _ in range(4)]
        b = [value_of(100000) for _ in range(100000)]
        cases.append((a, b))
    total = 0
    check = 0
    for a, b in cases:
        score = max_score(a, b)
        total += score
        check = (check * 31 + score % 1000000007 + 1000000007) % 1000000007
    print(f"45 cases of 100000 values: score sum {total}, checksum {check}")


main()
