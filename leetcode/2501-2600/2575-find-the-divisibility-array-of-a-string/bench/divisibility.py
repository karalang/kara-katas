# LeetCode #2575: Find the Divisibility Array of a String -- the ★ arm's
# running remainder, benched; mirrors divisibility.kara.


def divisibility_array(word, m):
    rest = 0
    div = []
    for c in word:
        rest = (rest * 10 + ord(c) - 48) % m
        div.append(1 if rest == 0 else 0)
    return div


seed = 2575


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    words = ["".join(chr(48 + next_random() % 10) for _ in range(5000)) for _ in range(100)]
    count = len(words)
    check = 0
    for p in range(200):
        start = check % count
        for i in range(count):
            m = next_random() % 1000 + 1
            div = divisibility_array(words[(start + i) % count], m)
            s = 0
            for j, d in enumerate(div):
                s += d * (j + 1)
            check = (check * 31 + s + p) % 1000000007
    print(f"200 passes over 100 words of 5000 digits: checksum {check}")


main()
