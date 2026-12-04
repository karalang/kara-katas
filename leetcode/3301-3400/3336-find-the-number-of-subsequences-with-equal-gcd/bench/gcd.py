# LeetCode #3336 -- the bench, in Python, the same as gcd.kara: a table by the gcds of the two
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


def main():
    # 4 arrays of 200 numbers, the constraints' most, from 1 to 200, the
    # largest, all drawn before any is answered
    seed = [3336]
    arrays = [[1 + next_random(seed) % 200 for _ in range(200)] for _ in range(4)]
    total = 0
    check = 0
    for nums in arrays:
        count = subsequence_pair_count(nums)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"{len(arrays)} arrays of 200 numbers: sum {total}, checksum {check}")


main()
