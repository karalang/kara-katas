# LeetCode #2645: Minimum Additions to Make Valid String -- the ★ arm in
# Python, benched: a new copy of "abc" wherever a letter is not after the
# one before it, 3 per copy minus the length, and the same workload as
# additions.kara.

seed = 2645


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def add_minimum(letters):
    copies = 1
    for i in range(1, len(letters)):
        if letters[i] <= letters[i - 1]:
            copies += 1
    return 3 * copies - len(letters)


def main():
    n = 1000000
    abc = "abc"
    letters = [abc[next_random() % 3] for _ in range(n)]
    check = 0
    for p in range(150):
        for _ in range(100):
            hi = next_random()
            i = (hi * 32768 + next_random()) % n
            letters[i] = abc[next_random() % 3]
        check = (check * 1009 + add_minimum(letters) + p) % 1000000007
    print(f"150 passes over 1000000 letters: checksum {check}")


main()
