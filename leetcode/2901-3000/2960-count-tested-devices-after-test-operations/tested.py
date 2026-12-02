# LeetCode #2960: Count Tested Devices After Test Operations -- mirror of
# tested.kara (★): a running count, each device tested when its battery
# is above the number tested before it.


def count_tested_devices(battery):
    tested = 0
    for b in battery:
        if b > tested:
            tested += 1
    return tested


seed = 2960


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{count_tested_devices([1, 1, 2, 1, 3])} {count_tested_devices([0, 1, 2])}")
    print(f"{count_tested_devices([100] * 100)} {count_tested_devices(list(range(100)))}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 100
        top = [3, 20, 100][next_random() % 3]
        battery = [next_random() % (top + 1) for _ in range(n)]
        tested = count_tested_devices(battery)
        total += tested
        check = (check * 31 + tested) % 1000000007
    print(f"20000 random cases: {total} tested, checksum {check}")


main()
