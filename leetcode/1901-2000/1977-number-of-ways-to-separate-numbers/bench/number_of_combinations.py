# LeetCode #1977 bench: ten strings of 1500 digits from 1 to 3 drawn once;
# then 20 calls of the ★ arm, each on the string the checksum so far picks.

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


seed = 1977


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


nums = ["".join(str(1 + next_random() % 3) for _ in range(1500)) for _ in range(10)]
check = 0
for _ in range(20):
    check = (check * 31 + number_of_combinations(nums[check % 10])) % MOD
print(f"20 calls: checksum {check}")
