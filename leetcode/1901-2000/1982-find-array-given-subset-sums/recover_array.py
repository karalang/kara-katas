# LeetCode #1982: Find Array Given Subset Sums -- the ★ arm in Python


def recover_array(n, sums):
    # the two smallest sums differ by the smallest magnitude `d` among the
    # values; the sums split into those without that value and those with
    # it, paired off from the smallest up by two pointers over the sorted
    # list. The value is `d` when the half without it still holds a zero,
    # and `-d` otherwise, and the search goes on in the half that does
    cur = sorted(sums)
    answer = []
    for _ in range(n):
        d = cur[1] - cur[0]
        used = [False] * len(cur)
        without, with_ = [], []
        j = 0
        for i in range(len(cur)):
            if used[i]:
                continue
            used[i] = True
            if j <= i:
                j = i + 1
            while used[j] or cur[j] != cur[i] + d:
                j += 1
            used[j] = True
            without.append(cur[i])
            with_.append(cur[j])
        if 0 in without:
            answer.append(d)
            cur = without
        else:
            answer.append(-d)
            cur = with_
    return answer


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def subset_sums(values):
    sums = [0]
    for v in values:
        sums = sums + [s + v for s in sums]
    return sums


def valid(n, sums, answer):
    return len(answer) == n and sorted(subset_sums(answer)) == sorted(sums)


def random_case(n, limit):
    values = []
    for _ in range(n):
        a = next_random()
        b = next_random()
        values.append((a * 32768 + b) % (2 * limit + 1) - limit)
    sums = subset_sums(values)
    for i in range(len(sums) - 1, 0, -1):
        j = next_random() % (i + 1)
        sums[i], sums[j] = sums[j], sums[i]
    return sums


def verdict(n, sums):
    return "ok" if valid(n, sums, recover_array(n, sums)) else "WRONG"


def main():
    global seed
    one = verdict(3, [-3, -2, -1, 0, 0, 1, 2, 3])
    two = verdict(2, [0, 0, 0, 0])
    three = verdict(4, [0, 0, 5, 5, 4, -1, 4, 9, 9, -1, 4, 3, 4, 8, 3, 8])
    print(f"examples: {one} {two} {three}")
    edges = [
        verdict(1, [0, 7]),
        verdict(1, [-7, 0]),
        verdict(1, [0, 0]),
        verdict(2, [0, 5, 5, 10]),
        verdict(2, [0, 3, -3, 0]),
        verdict(2, subset_sums([10000, -10000])),
    ]
    print(f"edges: {' '.join(edges)}")
    seed = 1982
    high = subset_sums([666] * 15)
    mixed_sums = subset_sums([-714] * 14 + [0])
    random = random_case(15, 666)
    print(f"the most: {verdict(15, high)} {verdict(15, mixed_sums)} {verdict(15, random)}")
    good = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        sums = random_case(n, 6)
        if valid(n, sums, recover_array(n, sums)):
            good += 1
    print(f"3000 random cases: {good} valid")


main()
