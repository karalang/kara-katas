# Bench for LeetCode #3725: the star
# arm on 100 cases generated in the
# loop, each a 60x60 matrix with values
# in 1..150, from the LCG seeded 3725
# (state = (state * 1103515245 + 12345)
# % 2147483648, draw = state / 65536),
# continuing across cases. Each case
# runs the Mobius inclusion: dp[d] is
# the product over rows of that row's
# count of multiples of d, and the
# answer is mu(d) * dp[d] summed over
# d, modulo 1000000007. Generation is
# inside the timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# ((check * 131 + ans) % 1000000007 +
# 1000000007) % 1000000007 and prints
# "100 cases: checksum N".




def mobius(d):
    n = d
    cnt = 0
    p = 2
    while p * p <= n:
        if n % p == 0:
            cnt += 1
            n //= p
            if n % p == 0:
                return 0
        p += 1
    if n > 1:
        cnt += 1
    if cnt % 2 == 1:
        return -1
    return 1


def count_coprime(mat):
    modv = 1000000007
    mx = 0
    for row in mat:
        for x in row:
            if x > mx:
                mx = x
    dp = [1] * (mx + 1)
    for row in mat:
        freq = [0] * (mx + 1)
        for x in row:
            freq[x] += 1
        for d in range(1, mx + 1):
            cnt = 0
            mult = d
            while mult <= mx:
                cnt += freq[mult]
                mult += d
            dp[d] = dp[d] * cnt % modv
    ans = 0
    for d in range(1, mx + 1):
        ans += mobius(d) * dp[d]
    return ((ans % modv) + modv) % modv



def main():
    seed = 3725
    check = 0
    for _ in range(100):
        mat = []
        for _r in range(60):
            row = []
            for _c in range(60):
                seed = (seed * 1103515245
                        + 12345) % 2147483648
                row.append(seed // 65536 % 150
                           + 1)
            mat.append(row)
        check = ((check * 131
                  + count_coprime(mat))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"100 cases: checksum {check}")


if __name__ == "__main__":
    main()
