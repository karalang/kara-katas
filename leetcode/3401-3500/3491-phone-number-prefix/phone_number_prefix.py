#!/usr/bin/env python3
# LeetCode #3491: Phone Number Prefix -- Python
# mirror of the star arm: insert every number into
# a digit trie held as an arena (children[node] is
# a row of 10 child node indices, -1 for absent;
# terminal[node] marks the end of an inserted
# number; node 0 is the root). A walk that passes
# through a terminal node, ends on a terminal node
# (a duplicate), or ends on a node with a child
# (a prefix of an earlier number) answers False.


def phone_prefix(numbers):
    children = [[-1] * 10]
    terminal = [False]
    for s in numbers:
        node = 0
        for c in s:
            if terminal[node]:
                return False
            d = ord(c) - 48
            if children[node][d] == -1:
                children[node][d] = len(children)
                children.append([-1] * 10)
                terminal.append(False)
            node = children[node][d]
        if terminal[node]:
            return False
        for d in range(10):
            if children[node][d] != -1:
                return False
        terminal[node] = True
    return True


def fold_check(check, got):
    return (check * 131 + (1 if got else 0)) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_number(seed, length, digit_mod):
    chars = []
    for _i in range(length):
        seed, r = next_random(seed)
        chars.append(str(r % digit_mod))
    return seed, "".join(chars)


def main():
    shown = [
        phone_prefix(["911", "91125", "222"]),
        phone_prefix(["123", "456", "789"]),
        phone_prefix(["5"]),
        phone_prefix(["12", "12"]),
        phone_prefix(["1", "12", "123"]),
        phone_prefix(["123", "12"]),
        phone_prefix(["012", "12"]),
        phone_prefix(["0", "00"]),
        phone_prefix(["111", "222", "333"]),
        phone_prefix(["222", "91125", "911"]),
        phone_prefix(["12", "1234", "999"]),
        phone_prefix(["12", "13", "14"]),
        phone_prefix(["0"]),
        phone_prefix(["0", "1", "2"]),
        phone_prefix(["10", "100", "101"]),
        phone_prefix(["100", "101", "102"]),
        phone_prefix(["999", "99"]),
        phone_prefix(["01", "001", "0001"]),
        phone_prefix(["123456789012345"]),
        phone_prefix(["123456789012345", "12345678901234"]),
        phone_prefix(["555", "556", "557"]),
        phone_prefix(["5", "55", "555"]),
    ]
    print(" ".join(str(x).lower() for x in shown))
    # the big line: n = 2000 strings of length 8,
    # digits drawn in order from the LCG (seed
    # 1234567), sized so the brute arm's pairwise
    # scan (about 4M starts_with checks) still
    # finishes while the star and solution arms
    # handle far larger inputs. The checksum folds
    # in the answer as 1 or 0.
    seed = 1234567
    big = []
    for _i in range(2000):
        seed, s = random_number(seed, 8, 10)
        big.append(s)
    print(f"big case: checksum {fold_check(0, phone_prefix(big))}")
    # 1000 random cases from the LCG (seed 3491):
    # n in 1..8 drawn first, then for each string a
    # length in 1..4 and digits from 0..2, a small
    # alphabet so prefixes and duplicates are common.
    seed = 3491
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        numbers = []
        for _i in range(n):
            seed, r = next_random(seed)
            length = 1 + r % 4
            seed, s = random_number(seed, length, 3)
            numbers.append(s)
        check = fold_check(check, phone_prefix(numbers))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
