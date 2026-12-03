# LeetCode #3290 -- Python mirror of score.kara: best[j] is the largest
# score with the first j values of a matched to indices of b seen so
# far; each b[i] extends every stage by one, the stages taken from the
# last down so that b[i] is used at most once.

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


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    global seed
    examples = [
        ([3, 2, 5, 6], [2, -6, 4, -5, -3, 2, -7]),
        ([-1, 4, 5, -2], [-5, -1, -3, -2, -4]),
        ([1, 2, 3, 4], [4, 3, 2, 1]),
        ([1, 1, 1, 1], [1, 1, 1, 1, 1, 1]),
        ([-3, -1, -4, -1], [5, 9, 2, 6, 5, 3]),
    ]
    print(show([max_score(a, b) for a, b in examples]))
    seed = 3290
    b = [value_of(100000) for _ in range(100000)]
    big = []
    for _ in range(3):
        a = [value_of(100000) for _ in range(4)]
        big.append(max_score(a, b))
    big.append(max_score([100000, 100000, 100000, 100000], b))
    print(show(big))
    total = 0
    check = 0
    for _ in range(3000):
        a = [value_of(10) for _ in range(4)]
        n = 4 + next_random() % 9
        b = [value_of(10) for _ in range(n)]
        score = max_score(a, b)
        total += score
        check = (check * 31 + score % 1000000007 + 1000000007) % 1000000007
    print(f"3000 random cases: score sum {total}, checksum {check}")


main()
