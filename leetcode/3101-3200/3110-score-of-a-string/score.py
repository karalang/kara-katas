# LeetCode #3110 -- the ★ arm's mirror: the bytes beside their own
# tail, each pair's absolute difference summed.


def score_of_string(s):
    b = s.encode()
    return sum(abs(x - y) for x, y in zip(b, b[1:]))


seed = 3110


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def letters(n):
    return "".join(chr(ord("a") + next_random() % 26) for _ in range(n))


def main():
    print(f"{score_of_string('hello')} {score_of_string('zaz')}")
    wide = letters(200000)
    zigzag = "abcdefghijklmnopqrstuvwxyzyxwvutsrqponmlkjihgfedcb" * 4000
    print(f"{score_of_string(wide)} {score_of_string(zigzag)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 2 + next_random() % 29
        score = score_of_string(letters(n))
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"20000 random strings: score sum {total}, checksum {check}")


main()
