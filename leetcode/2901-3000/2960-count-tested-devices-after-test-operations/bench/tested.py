# LeetCode #2960: Count Tested Devices After Test Operations -- Python
# mirror of tested.kara (★): a running count, each device tested when
# its battery is above the number tested before it.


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
    count, rounds = 100000, 3
    cases = [[next_random() % 101 for _ in range(100)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for battery in cases:
            check = (check * 31 + count_tested_devices(battery) + rnd) % 1000000007
    print(f"{count} rows of 100 devices, {rounds} rounds: checksum {check}")


main()
