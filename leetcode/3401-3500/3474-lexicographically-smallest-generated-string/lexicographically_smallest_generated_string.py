#!/usr/bin/env python3
# LeetCode #3474: Lexicographically Smallest Generated
# String -- Python mirror of the star arm: start from
# all 'a', write every T window as str2 marking those
# positions fixed (a disagreement is impossible), then
# break each F window that still equals str2 at its
# rightmost unfixed position, 'a' to 'b'.


def generate_string(str1, str2):
    n, m = len(str1), len(str2)
    ans = ["a"] * (n + m - 1)
    fixed = [False] * (n + m - 1)
    for i in range(n):
        if str1[i] == "T":
            for j in range(m):
                if fixed[i + j] and ans[i + j] != str2[j]:
                    return ""
                ans[i + j] = str2[j]
                fixed[i + j] = True
    for i in range(n):
        if str1[i] == "F":
            same = True
            for j in range(m):
                if ans[i + j] != str2[j]:
                    same = False
                    break
            if same:
                flipped = False
                j = i + m
                while j > i:
                    j -= 1
                    if not fixed[j]:
                        ans[j] = "b"
                        flipped = True
                        break
                if not flipped:
                    return ""
    return "".join(ans)


def fold_answer(check, ans):
    c = (check * 131 + len(ans)) % 1000000007
    for byte in ans.encode():
        c = (c * 131 + byte) % 1000000007
    return c


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    shown = [
        generate_string("TFTF", "ab"),
        generate_string("TFTF", "abc"),
        generate_string("F", "d"),
        generate_string("T", "a"),
        generate_string("F", "a"),
        generate_string("T", "z"),
        generate_string("FF", "aa"),
        generate_string("FFF", "aa"),
        generate_string("TT", "aa"),
        generate_string("TT", "ab"),
        generate_string("TTT", "aaa"),
        generate_string("TFT", "aaa"),
        generate_string("FT", "aa"),
        generate_string("TF", "aa"),
        generate_string("FF", "b"),
        generate_string("F", "aa"),
        generate_string("F", "ba"),
        generate_string("T", "ba"),
        generate_string("FFFF", "a"),
        generate_string("TTTT", "abab"),
        generate_string("TFT", "aba"),
        generate_string("FTF", "aba"),
        generate_string("FF", "aaa"),
        generate_string("F", "aaa"),
        generate_string("TFTF", "ba"),
    ]
    print(" | ".join(x if x else "<empty>" for x in shown))
    # the big line: n = 10000 and m = 500 (both constraint
    # maxima), str1 a 'T' then all 'F', str2 all 'a' -- the
    # first window is fixed to 'a's and every 500th byte
    # after it flips to 'b' to break an F window.
    big = generate_string("T" + "F" * 9999, "a" * 500)
    print(f"big case: len {len(big)} checksum {fold_answer(0, big)}")
    # 2000 random cases from the LCG, within the
    # constraints: n in 1..8, m in 1..4, str1 over T/F and
    # str2 over a..c, drawn in that order -- the small
    # alphabet keeps T conflicts, F repairs and empty
    # answers all common.
    seed = 3474
    check = 0
    for _ in range(2000):
        seed, r = next_random(seed)
        n = 1 + r % 8
        seed, r = next_random(seed)
        m = 1 + r % 4
        str1 = ""
        for _i in range(n):
            seed, r = next_random(seed)
            str1 += "TF"[r % 2]
        str2 = ""
        for _i in range(m):
            seed, r = next_random(seed)
            str2 += "abc"[r % 3]
        check = fold_answer(check, generate_string(str1, str2))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
