# LeetCode #1997: First Day Where You Have Been in All the Rooms -- bench,
# the ★ arm in Python

MOD = 1_000_000_007


def first_day_been_in_all_rooms(next_visit):
    n = len(next_visit)
    first = [0] * n
    for i in range(n - 1):
        first[i + 1] = (2 * first[i] - first[next_visit[i]] + 2 + MOD) % MOD
    return first[n - 1]


seed = 1997


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = []
    for _ in range(10):
        lists.append([next_random() % (i + 1) for i in range(100000)])
    check = 0
    for _ in range(150):
        check = (check * 31 + first_day_been_in_all_rooms(lists[check % 10])) % 1000000007
    print(f"150 calls: checksum {check}")


main()
