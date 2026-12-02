# LeetCode #1945: Sum of Digits of String After Convert -- the ★ arm in Python


def get_lucky(s, k):
    # the first transform from the letters, each position giving its
    # digits, then `k - 1` more digit sums
    total = 0
    for b in s.encode():
        p = b - ord("a") + 1
        total += p // 10 + p % 10
    for _ in range(1, k):
        nxt = 0
        while total > 0:
            nxt += total % 10
            total //= 10
        total = nxt
    return total


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def letters(n):
    return "".join(chr(ord("a") + next_random() % 26) for _ in range(n))


def main():
    global seed
    print(get_lucky("iiii", 1), get_lucky("leetcode", 2), get_lucky("zbax", 2))
    print(get_lucky("a", 1), get_lucky("z", 1), get_lucky("z", 10), get_lucky("j", 1), get_lucky("tt", 1))
    seed = 1945
    zs = "z" * 100
    long = letters(100)
    most = 0
    for k in range(1, 11):
        most = most * 31 + get_lucky(long, k)
    print(f"the most: {get_lucky(zs, 1)} {get_lucky(zs, 2)} {get_lucky(zs, 10)}, checksum {most}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 10
        k = 1 + next_random() % 10
        check = (check * 31 + get_lucky(letters(n), k)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
