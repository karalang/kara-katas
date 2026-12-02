# LeetCode #1974: Minimum Time to Type Word Using Special Typewriter -- the ★ arm in Python


def min_time_to_type(word):
    at = "a"
    seconds = 0
    for c in word:
        d = abs(ord(c) - ord(at))
        seconds += min(d, 26 - d) + 1
        at = c
    return seconds


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word(n):
    return "".join(chr(ord("a") + next_random() % 26) for _ in range(n))


def main():
    global seed
    print(f"{min_time_to_type('abc')} {min_time_to_type('bza')} {min_time_to_type('zjpc')}")
    edges = [min_time_to_type("a"), min_time_to_type("n"), min_time_to_type("o"), min_time_to_type("aaaa"), min_time_to_type("az")]
    print(" ".join(str(e) for e in edges))
    seed = 1974
    far = "an" * 50
    zs = "z" * 100
    random = random_word(100)
    print(f"the most: {min_time_to_type(far)} {min_time_to_type(zs)} {min_time_to_type(random)}")
    check = 0
    total = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        w = random_word(n)
        t = min_time_to_type(w)
        total += t
        check = (check * 31 + t) % 1000000007
    print(f"3000 random cases: {total} seconds in all, checksum {check}")


main()
