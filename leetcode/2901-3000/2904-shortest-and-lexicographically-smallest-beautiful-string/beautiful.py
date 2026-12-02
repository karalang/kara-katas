# LeetCode #2904: Shortest and Lexicographically Smallest Beautiful
# String -- the Python mirror of the ★ arm (beautiful.kara): every span
# from a one to the one k - 1 ones later, the shortest kept, the
# smallest among equals.


def shortest_beautiful_substring(s, k):
    ones = [i for i, c in enumerate(s) if c == "1"]
    best = ""
    for i in range(len(ones) - k + 1):
        span = s[ones[i]:ones[i + k - 1] + 1]
        if len(best) == 0 or len(span) < len(best) or (len(span) == len(best) and span < best):
            best = span
    return best


seed = 2904


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    a = shortest_beautiful_substring("100011001", 3)
    b = shortest_beautiful_substring("1011", 2)
    c = shortest_beautiful_substring("000", 1)
    print(f"[{a}] [{b}] [{c}]")
    ones = "1" * 100
    sevens = "".join("1" if i % 7 == 3 else "0" for i in range(100))
    al = shortest_beautiful_substring(ones, 100)
    spaced = shortest_beautiful_substring(sevens, 14)
    print(f"{len(al)} {len(spaced)} {spaced}")
    empty = total = check = 0
    for _ in range(20000):
        n = next_random() % 100 + 1
        chance = next_random() % 100 + 1
        s = "".join("1" if next_random() % 100 < chance else "0" for _ in range(n))
        k = next_random() % n + 1
        got = shortest_beautiful_substring(s, k)
        if len(got) == 0:
            empty += 1
        total += len(got)
        check = (check * 31 + len(got)) % 1000000007
        for ch in got:
            check = (check * 3 + (2 if ch == "1" else 1)) % 1000000007
    print(f"20000 random cases: {empty} empty, lengths total {total}, checksum {check}")


main()
