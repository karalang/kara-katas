# LeetCode #1977: Number of Ways to Separate Numbers -- the ★ arm in Python

MOD = 1000000007


def number_of_combinations(num):
    # `lcp[i][j]`, the longest common prefix of the suffixes at `i` and `j`,
    # compares two pieces of one length in one step; `upto[j][len]` counts
    # the splits of the first `j` digits whose last piece has `len` digits
    # or fewer. A piece of `len` digits ending at `j` follows any shorter
    # piece, and one of the same length that is no larger
    s = num
    n = len(s)
    lcp = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        row, below = lcp[i], lcp[i + 1]
        for j in range(n - 1, i, -1):
            if s[i] == s[j]:
                row[j] = below[j + 1] + 1
    upto = [[0] * (n + 1) for _ in range(n + 1)]
    for j in range(1, n + 1):
        for ln in range(1, j + 1):
            i = j - ln
            ways = 0
            if s[i] != "0":
                if i == 0:
                    ways = 1
                else:
                    ways = upto[i][min(ln - 1, i)]
                    if ln <= i:
                        k = i - ln
                        same = lcp[k][i]
                        if same >= ln or s[k + same] < s[i + same]:
                            ways = (ways + upto[i][ln] - upto[i][ln - 1]) % MOD
            upto[j][ln] = (upto[j][ln - 1] + ways) % MOD
    return upto[n][n]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_digits(n, first, top):
    s = ""
    for i in range(n):
        low = first if i == 0 else 0
        s += str(low + next_random() % (top - low + 1))
    return s


def main():
    global seed
    print(f"{number_of_combinations('327')} {number_of_combinations('094')} {number_of_combinations('0')}")
    edges = [number_of_combinations(x) for x in ["1", "11", "21", "100", "1111111111", "123456789"]]
    print(" ".join(str(e) for e in edges))
    seed = 1977
    ones = "1" * 3500
    zeros = "1" + "0" * 3499
    random = random_digits(3500, 1, 9)
    print(f"the most: {number_of_combinations(ones)} {number_of_combinations(zeros)} {number_of_combinations(random)}")
    check = 0
    none = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        got = number_of_combinations(random_digits(n, 0, 2))
        if got == 0:
            none += 1
        check = (check * 31 + got) % 1000000007
    print(f"3000 random cases: {none} with no split, checksum {check}")


main()
