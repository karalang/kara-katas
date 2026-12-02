# LeetCode #2912: Number of Ways to Reach Destination in the Grid -- the
# Python mirror of the ★ arm (ways.kara): four counts, by whether the
# current cell shares the destination's row, its column, both or neither.

MOD = 1000000007


def number_of_ways(n, m, k, source, dest):
    same_row = source[0] == dest[0]
    same_col = source[1] == dest[1]
    at = 1 if same_row and same_col else 0
    row = 1 if same_row and not same_col else 0
    col = 1 if same_col and not same_row else 0
    other = 1 if not same_row and not same_col else 0
    for _ in range(k):
        at, row, col, other = (
            (row + col) % MOD,
            (at * (m - 1) + row * (m - 2) + other) % MOD,
            (at * (n - 1) + col * (n - 2) + other) % MOD,
            (row * (n - 1) + col * (m - 1) + other * (n + m - 4)) % MOD,
        )
    return at


seed = 2912


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(number_of_ways(3, 2, 2, [1, 1], [2, 2]), number_of_ways(3, 4, 3, [1, 2], [2, 3]))
    total = check = 0
    for c in range(303):
        big = next_random() % 2 == 0
        if big:
            n = 2 + (next_random() * 32768 + next_random()) % 999999999
            m = 2 + (next_random() * 32768 + next_random()) % 999999999
        else:
            n = 2 + next_random() % 5
            m = 2 + next_random() % 5
        k = 1 + next_random() % 2000 if c < 300 else 100000
        source = [1 + next_random() % n, 1 + next_random() % m]
        dest = [source[0] if next_random() % 3 == 0 else 1 + next_random() % n,
                source[1] if next_random() % 3 == 0 else 1 + next_random() % m]
        ways = number_of_ways(n, m, k, source, dest)
        total = (total + ways) % MOD
        check = (check * 31 + ways) % 1000000007
    print(f"303 random cases: ways total {total}, checksum {check}")


main()
