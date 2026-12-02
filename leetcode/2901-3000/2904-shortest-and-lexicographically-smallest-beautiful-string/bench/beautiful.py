# LeetCode #2904: Shortest and Lexicographically Smallest Beautiful
# String -- the bench's Python mirror (see beautiful.kara).


def shortest_beautiful_substring(s, k):
    ones = [i for i, c in enumerate(s) if c == "1"]
    best = ""
    for i in range(len(ones) - k + 1):
        span = s[ones[i]:ones[i + k - 1] + 1]
        if len(best) == 0 or len(span) < len(best) or (len(span) == len(best) and span < best):
            best = span
    return best


def main():
    seed = 2904

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 100000, 10, 100
    cases = []
    for _ in range(count):
        chance = next_random() % 100 + 1
        s = "".join("1" if next_random() % 100 < chance else "0" for _ in range(n))
        k = next_random() % 20 + 1
        cases.append((s, k))
    total = 0
    check = 0
    for rnd in range(rounds):
        for s, k in cases:
            got = shortest_beautiful_substring(s, k)
            total += len(got)
            check = (check * 31 + len(got) + rnd) % 1000000007
    print(f"{count} strings of {n}, {rounds} rounds: lengths total {total}, checksum {check}")


main()
