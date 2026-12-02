# LeetCode #2957: Remove Adjacent Almost-Equal Characters -- mirror of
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


def random_text(n, kinds):
    return "".join("abcdefghijklmnopqrstuvwxyz"[next_random() % kinds] for _ in range(n))


def main():
    print(f"{remove_almost_equal_characters('aaaaa')} {remove_almost_equal_characters('abddez')} {remove_almost_equal_characters('zyxyxyz')}")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    zigzag = "".join(alphabet[i % 50 if i % 50 < 25 else 49 - i % 50] for i in range(100))
    apart = "".join("a" if i % 2 == 0 else "z" for i in range(100))
    print(f"{remove_almost_equal_characters(zigzag)} {remove_almost_equal_characters(apart)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 100
        kinds = [2, 5, 26][next_random() % 3]
        text = random_text(n, kinds)
        changes = remove_almost_equal_characters(text)
        total += changes
        check = (check * 31 + changes) % 1000000007
    print(f"20000 random cases: {total} changes, checksum {check}")


main()
