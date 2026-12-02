# LeetCode #1981: Minimize the Difference Between Target and Chosen Elements -- the ★ arm in Python


def minimize_the_difference(mat, target):
    # the sums reachable with one value from each row so far, as a list of
    # flags up to the largest possible sum, 70 rows of 70; each row's
    # flags made from the last row's, every reachable sum plus every value
    most = 70 * 70
    reach = [False] * (most + 1)
    reach[0] = True
    for row in mat:
        nxt = [False] * (most + 1)
        for s in range(most + 1):
            if reach[s]:
                for v in row:
                    if s + v <= most:
                        nxt[s + v] = True
        reach = nxt
    return min(abs(s - target) for s in range(most + 1) if reach[s])


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_matrix(m, n, top):
    return [[1 + next_random() % top for _ in range(n)] for _ in range(m)]


def main():
    global seed
    one = minimize_the_difference([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 13)
    two = minimize_the_difference([[1], [2], [3]], 100)
    three = minimize_the_difference([[1, 2, 9, 8, 7]], 6)
    print(f"{one} {two} {three}")
    edges = [
        minimize_the_difference([[5]], 5),
        minimize_the_difference([[70]], 1),
        minimize_the_difference([[1, 1], [1, 1]], 800),
        minimize_the_difference([[3, 7], [3, 7]], 9),
        minimize_the_difference([[2, 4, 6, 8]], 5),
    ]
    print(" ".join(str(e) for e in edges))
    seed = 1981
    high = [[70] * 70 for _ in range(70)]
    low = [[1] * 70 for _ in range(70)]
    random = random_matrix(70, 70, 70)
    raised = [[v + 9 for v in r] for r in random_matrix(70, 70, 61)]
    a = minimize_the_difference(high, 1)
    b = minimize_the_difference(low, 800)
    c = minimize_the_difference(random, 800)
    d = minimize_the_difference(raised, 650)
    print(f"the most: {a} {b} {c} {d}")
    check = 0
    exact = 0
    for _ in range(3000):
        m = 1 + next_random() % 5
        n = 1 + next_random() % 5
        mat = random_matrix(m, n, 10)
        target = 1 + next_random() % 60
        got = minimize_the_difference(mat, target)
        if got == 0:
            exact += 1
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {exact} on the target, checksum {check}")


main()
