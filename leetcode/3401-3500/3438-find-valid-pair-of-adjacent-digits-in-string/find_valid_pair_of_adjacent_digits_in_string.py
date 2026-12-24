#!/usr/bin/env python3
# LeetCode #3438: Find Valid Pair of Adjacent Digits in
# String -- Python mirror of the star arm: count every
# digit once into a frequency table indexed by digit
# value, then walk the adjacent pairs left to right and
# take the first whose digits differ and whose table
# entries equal the digits themselves. Output is
# byte-identical to the Kara arms.


def find_valid_pair(s):
    freq = [0] * 10
    for ch in s:
        freq[ord(ch) - 48] += 1
    for i in range(len(s) - 1):
        a = ord(s[i]) - 48
        b = ord(s[i + 1]) - 48
        if a != b and freq[a] == a and freq[b] == b:
            return s[i : i + 2]
    return ""


def show(ans):
    return ans if ans else "[]"


def fold_answer(check, ans):
    got = (ord(ans[0]) - 48) * 10 + (ord(ans[1]) - 48) if ans else 0
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n, m):
    chars = []
    for _ in range(n):
        seed, r = next_random(seed)
        chars.append(chr(ord("1") + r % m))
    return seed, "".join(chars)


def main():
    shown = [
        show(find_valid_pair("2523533")),
        show(find_valid_pair("221")),
        show(find_valid_pair("22")),
        show(find_valid_pair("")),
        show(find_valid_pair("1")),
        show(find_valid_pair("12")),
        show(find_valid_pair("122")),
        show(find_valid_pair("212")),
        show(find_valid_pair("44441")),
        show(find_valid_pair("123")),
        show(find_valid_pair("122333")),
        show(find_valid_pair("321123")),
        show(find_valid_pair("111222333")),
        show(find_valid_pair("2332")),
        show(find_valid_pair("1221")),
    ]
    print(" | ".join(shown))
    # the big line: the constraint-maximum length 100 --
    # ninety '8's (count 90, never good), nine '9's and a
    # '1', so the only valid pair is the last one, "91".
    big = "8" * 90 + "9" * 9 + "1"
    print(f"big case: length 100, answer {find_valid_pair(big)}")
    # 2000 random cases: 2..20 digits over '1'..='m' with
    # m in 1..5.
    seed = 3438
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 2 + r % 19
        seed, r = next_random(seed)
        m = 1 + r % 5
        seed, s = random_string(seed, n, m)
        check = fold_answer(check, find_valid_pair(s))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
