#!/usr/bin/env python3
# Bench for LeetCode #3579: the star arm on
# 40 cases of n = 100 (the constraint
# ceiling), generated in the loop from the
# LCG (seed 3579, continuing across cases):
# each word is 100 letters drawn uniform
# over a-z, word1 first, then word2.
# Generation is inside the timed region for
# every implementation. The sink folds every
# answer as check = (check * 131 + got %
# 1000000007) % 1000000007 and prints
# "40 cases: checksum N".


def min_operations(word1, word2):
    a = [ord(c) - 97 for c in word1]
    b = [ord(c) - 97 for c in word2]
    n = len(a)
    dp = [1000000] * (n + 1)
    dp[0] = 0
    wait = [0] * 676
    touched = []
    rwait = [0] * 676
    rtouched = []
    for l in range(n):
        mism = 0
        pairs = 0
        for r in range(l + 1, n + 1):
            i = r - 1
            if a[i] != b[i]:
                mism += 1
                rev = b[i] * 26 + a[i]
                if wait[rev] > 0:
                    wait[rev] -= 1
                    pairs += 1
                else:
                    cell = a[i] * 26 + b[i]
                    if wait[cell] == 0:
                        touched.append(cell)
                    wait[cell] += 1
            best = mism - pairs
            if best > 1:
                rmism = 0
                rpairs = 0
                for t in range(l, r):
                    x = a[l + r - 1 - t]
                    y = b[t]
                    if x != y:
                        rmism += 1
                        rev = y * 26 + x
                        if rwait[rev] > 0:
                            rwait[rev] -= 1
                            rpairs += 1
                        else:
                            cell = x * 26 + y
                            if rwait[cell] == 0:
                                rtouched.append(cell)
                            rwait[cell] += 1
                        if 1 + rmism - rpairs >= best:
                            break
                rcost = 1 + rmism - rpairs
                if rcost < best:
                    best = rcost
                for cell in rtouched:
                    rwait[cell] = 0
                rtouched.clear()
            cand = dp[l] + best
            if cand < dp[r]:
                dp[r] = cand
        for cell in touched:
            wait[cell] = 0
        touched.clear()
    return dp[n]


def main():
    seed = 3579
    check = 0
    for _case in range(40):
        chars = []
        for _i in range(100):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chars.append(chr(97 + (seed // 65536) % 26))
        word1 = "".join(chars)
        chars = []
        for _i in range(100):
            seed = (seed * 1103515245 + 12345) % 2147483648
            chars.append(chr(97 + (seed // 65536) % 26))
        word2 = "".join(chars)
        got = min_operations(word1, word2)
        check = (check * 131 + got % 1000000007) % 1000000007
    print(f"40 cases: checksum {check}")


if __name__ == "__main__":
    main()
