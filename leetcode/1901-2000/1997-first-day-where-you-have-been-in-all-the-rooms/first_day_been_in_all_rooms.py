# LeetCode #1997: First Day Where You Have Been in All the Rooms -- the
# ★ arm in Python

MOD = 1_000_000_007


def first_day_been_in_all_rooms(next_visit):
    n = len(next_visit)
    first = [0] * n
    for i in range(n - 1):
        first[i + 1] = (2 * first[i] - first[next_visit[i]] + 2 + MOD) % MOD
    return first[n - 1]


# ---- test harness ----------------------------------------------------------

seed = 1997


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_visits(n):
    return [next_random() % (i + 1) for i in range(n)]


def main():
    a = first_day_been_in_all_rooms([0, 0])
    b = first_day_been_in_all_rooms([0, 0, 2])
    c = first_day_been_in_all_rooms([0, 1, 2, 0])
    print(f"{a} {b} {c}")
    edges = [
        first_day_been_in_all_rooms([0, 1]),
        first_day_been_in_all_rooms([0, 0, 0, 0, 0]),
        first_day_been_in_all_rooms([0, 1, 2, 3, 4]),
        first_day_been_in_all_rooms([0, 0, 1, 2, 3]),
    ]
    print(" ".join(str(x) for x in edges))
    itself = list(range(100000))
    zero = [0] * 100000
    rnd = random_visits(100000)
    print(f"the most: {first_day_been_in_all_rooms(itself)} {first_day_been_in_all_rooms(zero)} {first_day_been_in_all_rooms(rnd)}")
    check = 0
    most = 0
    for _ in range(3000):
        n = 2 + next_random() % 11
        got = first_day_been_in_all_rooms(random_visits(n))
        most = max(most, got)
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: the longest {most} days, checksum {check}")


main()
