# LeetCode #3307 -- Python mirror of character.kara: bit i of k - 1 set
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
    global seed
    alternate = [i % 2 for i in range(100)]
    examples = [(5, [0, 0, 0]), (10, [0, 1, 0, 1]), (1, [1]), (100000000000000, [1] * 47), (100000000000000, alternate)]
    print("[" + ", ".join(kth_character(k, operations) for k, operations in examples) + "]")
    seed = 3307
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 12
        operations = [next_random() % 2 for _ in range(n)]
        k = 1 + next_random() % (1 << n)
        check = (check * 31 + ord(kth_character(k, operations))) % 1000000007
    wide = 0
    for _ in range(2000):
        operations = [next_random() % 2 for _ in range(100)]
        a = next_random()
        b = next_random()
        c = next_random()
        k = 1 + ((a * 32768 + b) * 32768 + c) * 3 % 100000000000000
        wide = (wide * 31 + ord(kth_character(k, operations))) % 1000000007
    print(f"2000 small games: checksum {check}; 2000 of 100 operations: checksum {wide}")


main()
