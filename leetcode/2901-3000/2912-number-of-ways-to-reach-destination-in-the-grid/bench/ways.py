# LeetCode #2912: Number of Ways to Reach Destination in the Grid -- the
# bench's Python mirror (see ways.kara).

MOD = 1000000007


def number_of_ways(n, m, k, source, dest):
    same_row = source[0] == dest[0]
    same_col = source[1] == dest[1]
    at = 1 if same_row and same_col else 0
    row = 1 if same_row and not same_col else 0
    col = 1 if same_col and not same_row else 0
    other = 1 if not same_row and not same_col else 0
    for _ in range(k):
        next_at = (row + col) % MOD
        next_row = (at * (m - 1) + row * (m - 2) + other) % MOD
        next_col = (at * (n - 1) + col * (n - 2) + other) % MOD
        next_other = (row * (n - 1) + col * (m - 1) + other * (n + m - 4)) % MOD
        at, row, col, other = next_at, next_row, next_col, next_other
    return at


def main():
    seed = 2912

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, k = 200, 100000
    cases = []
    for _ in range(count):
        n = 2 + (next_random() * 32768 + next_random()) % 999999999
        m = 2 + (next_random() * 32768 + next_random()) % 999999999
        source = [1 + next_random() % n, 1 + next_random() % m]
        dest_row = source[0] if next_random() % 3 == 0 else 1 + next_random() % n
        dest_col = source[1] if next_random() % 3 == 0 else 1 + next_random() % m
        cases.append((n, m, source, [dest_row, dest_col]))
    total = 0
    check = 0
    for n, m, source, dest in cases:
        ways = number_of_ways(n, m, k, source, dest)
        total = (total + ways) % MOD
        check = (check * 31 + ways) % MOD
    print(f"{count} cases of {k} moves: ways total {total}, checksum {check}")


main()
