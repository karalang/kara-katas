#!/usr/bin/env python3
# LeetCode #3438 bench -- Python: the star arm (frequency
# table plus adjacent-pair scan) on 200000 random strings
# from the LCG: 2..20 digits over '1'..='m' with m in
# 1..5, the harness generation scaled up, so valid pairs
# occur often and the scan often stops early. The
# checksum folds in each answer as its two-digit value,
# or 0 for the empty answer.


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


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3438
    check = 0
    for _ in range(200000):
        seed, r = next_random(seed)
        n = 2 + r % 19
        seed, r = next_random(seed)
        m = 1 + r % 5
        chars = []
        for _v in range(n):
            seed, r = next_random(seed)
            chars.append(chr(ord("1") + r % m))
        ans = find_valid_pair("".join(chars))
        got = (ord(ans[0]) - 48) * 10 + (ord(ans[1]) - 48) if ans else 0
        check = (check * 131 + got) % 1000000007
    print(f"200000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
