#!/usr/bin/env python3
# LeetCode #3474 bench -- Python: the star arm (all 'a',
# T windows written and marked fixed, an F window that
# still equals str2 broken at its rightmost unfixed
# position) on 12 cases of n = 10000, m = 200, cycling
# three shapes so every branch does real work: all-F
# against all-'a' (every F window matches until a flip
# breaks it), alternating T/F against "ab" repeated
# (T windows written, F windows mismatching at once),
# and all-T against all-'a' (every window written).
# The checksum folds in each answer's length and bytes.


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


def main():
    check = 0
    for c in range(12):
        if c % 3 == 0:
            str1 = "F" * 10000
        elif c % 3 == 1:
            str1 = "TF" * 5000
        else:
            str1 = "T" * 10000
        str2 = "ab" * 100 if c % 3 == 1 else "a" * 200
        check = fold_answer(check, generate_string(str1, str2))
    print(f"12 cases: checksum {check}")


if __name__ == "__main__":
    main()
