# LeetCode #2575: Find the Divisibility Array of a String -- the ★ arm's
# running remainder, mirrored; prints what divisibility.kara prints.


def divisibility_array(word, m):
    rest = 0
    div = []
    for c in word:
        rest = (rest * 10 + ord(c) - ord("0")) % m
        div.append(1 if rest == 0 else 0)
    return div


seed = 2575


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [("998244353", 3), ("1010", 10), ("0", 1), ("0070", 7),
             ("999999999999999999", 999999999), ("1000000000", 1000000000)]
    for word, m in fixed:
        print(f"{word}, m = {m} -> {show(divisibility_array(word, m))}")
    for count, most, top in [(2000, 12, 20), (20, 1000, 60), (20, 1000, 1000000000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most + 1
            word = "".join(chr(ord("0") + next_random() % 10) for _ in range(n))
            hi = next_random()
            m = (hi * 32768 + next_random()) % top + 1
            for d in divisibility_array(word, m):
                total += d
                check = (check * 31 + d) % 1000000007
        print(f"{count} words of up to {most} digits, m to {top}: {total} divisible, checksum {check}")


if __name__ == "__main__":
    main()
