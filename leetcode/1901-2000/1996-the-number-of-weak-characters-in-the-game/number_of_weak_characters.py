# LeetCode #1996: The Number of Weak Characters in the Game -- the ★ arm
# in Python


def number_of_weak_characters(properties):
    srt = sorted(properties, key=lambda p: (-p[0], p[1]))
    most = 0
    weak = 0
    for p in srt:
        if p[1] < most:
            weak += 1
        most = max(most, p[1])
    return weak


# ---- test harness ----------------------------------------------------------

seed = 1996


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_characters(n, most):
    out = []
    for _ in range(n):
        a = 1 + next_random() % most
        d = 1 + next_random() % most
        out.append([a, d])
    return out


def main():
    a = number_of_weak_characters([[5, 5], [6, 3], [3, 6]])
    b = number_of_weak_characters([[2, 2], [3, 3]])
    c = number_of_weak_characters([[1, 5], [10, 4], [4, 3]])
    print(f"{a} {b} {c}")
    edges = [
        number_of_weak_characters([[3, 1], [3, 9]]),
        number_of_weak_characters([[1, 4], [9, 4]]),
        number_of_weak_characters([[5, 5], [5, 5]]),
        number_of_weak_characters([[1, 1], [2, 2], [3, 3], [4, 4]]),
        number_of_weak_characters([[7, 7], [1, 6], [6, 1], [3, 3], [7, 1]]),
    ]
    print(" ".join(str(x) for x in edges))
    chain = [[i + 1, i + 1] for i in range(100000)]
    same = [[100000, 100000] for _ in range(100000)]
    rnd = random_characters(100000, 100000)
    print(f"the most: {number_of_weak_characters(chain)} {number_of_weak_characters(same)} {number_of_weak_characters(rnd)}")
    weak = 0
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 9
        got = number_of_weak_characters(random_characters(n, 6))
        weak += got
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {weak} weak, checksum {check}")


main()
