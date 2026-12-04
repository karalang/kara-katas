# LeetCode #3336 -- the ★ arm in Python: a table by the gcds of the two
# subsequences, 0 for one still empty; each number left out or joining
# either; the pairs whose gcds are the same and not 0.

MOD = 1000000007


def gcd(a, b):
    return a if b == 0 else gcd(b, a % b)


def subsequence_pair_count(nums):
    m = max(nums)
    ways = [[0] * (m + 1) for _ in range(m + 1)]
    ways[0][0] = 1
    for x in nums:
        nxt = [row[:] for row in ways]
        for g1 in range(m + 1):
            for g2 in range(m + 1):
                w = ways[g1][g2]
                if w != 0:
                    first = gcd(g1, x)
                    nxt[first][g2] = (nxt[first][g2] + w) % MOD
                    second = gcd(g2, x)
                    nxt[g1][second] = (nxt[g1][second] + w) % MOD
        ways = nxt
    count = 0
    for g in range(1, m + 1):
        count = (count + ways[g][g]) % MOD
    return count


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    examples = [[1, 2, 3, 4], [10, 20, 30], [1, 1, 1, 1], [5], [2, 4], [6, 6]]
    print(show([subsequence_pair_count(nums) for nums in examples]))
    seed = [3336]
    turns = [[6, 10, 15][i % 3] for i in range(200)]
    random = [1 + next_random(seed) % 60 for _ in range(200)]
    big = [[200] * 200, turns, random]
    print(show([subsequence_pair_count(nums) for nums in big]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 10
        base = 1 + next_random(seed) % 4
        top = 1 + next_random(seed) % 12
        nums = [base * (1 + next_random(seed) % top) for _ in range(n)]
        count = subsequence_pair_count(nums)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
