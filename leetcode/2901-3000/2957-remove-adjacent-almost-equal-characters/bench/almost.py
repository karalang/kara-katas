# LeetCode #2957: Remove Adjacent Almost-Equal Characters -- Python mirror of
# almost.kara (★): greedy, the right letter of each almost-equal pair
# changed and the scan jumping past it.


def remove_almost_equal_characters(word):
    s = word.encode()
    changes = 0
    i = 1
    while i < len(s):
        if abs(s[i] - s[i - 1]) <= 1:
            changes += 1
            i += 2
        else:
            i += 1
    return changes


seed = 2957


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 200000, 3
    cases = ["".join("abcde"[next_random() % 5] for _ in range(100)) for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for word in cases:
            check = (check * 31 + remove_almost_equal_characters(word) + rnd) % 1000000007
    print(f"{count} words of 100 letters, {rounds} rounds: checksum {check}")


main()
