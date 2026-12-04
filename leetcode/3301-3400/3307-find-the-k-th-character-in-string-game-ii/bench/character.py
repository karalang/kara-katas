# LeetCode #3307 -- the bench, in Python, the same as character.kara: bit i of k - 1 set
# means the k-th character lies in the half added by operation i, which
# moved it on one letter if that operation was a 1.


def kth_character(k, operations):
    rest = k - 1
    shifts = 0
    i = 0
    while rest > 0:
        if rest & 1 == 1 and operations[i] == 1:
            shifts += 1
        rest >>= 1
        i += 1
    return chr(ord("a") + shifts % 26)


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    # 3600 games of 100 operations, the constraints' most, each asked
    # for 200 values of k up to 10^14, all drawn before any is answered
    global seed
    seed = 3307
    games = []
    for _ in range(3600):
        operations = [next_random() % 2 for _ in range(100)]
        ks = []
        for _ in range(200):
            a = next_random()
            b = next_random()
            c = next_random()
            ks.append(1 + ((a * 32768 + b) * 32768 + c) * 3 % 100000000000000)
        games.append((operations, ks))
    check = 0
    for operations, ks in games:
        for k in ks:
            check = (check * 31 + ord(kth_character(k, operations))) % 1000000007
    print(f"3600 games of 200 questions: checksum {check}")


main()
