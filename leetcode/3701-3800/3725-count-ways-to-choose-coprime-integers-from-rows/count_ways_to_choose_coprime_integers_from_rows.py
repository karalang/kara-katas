# LeetCode #3725: Count Ways to Choose
# Coprime Integers from Rows -- the star
# arm mirrored in Python. Mobius
# inclusion: dp[d] is the product over
# rows of that row's count of multiples
# of d, and the answer is the signed sum
# mu(d) * dp[d] modulo 1000000007. The
# output is byte-identical to the Kara
# arms.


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


def fold(check, val):
    return ((check * 131 + val) % 1000000007
            + 1000000007) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_mat(rows, cols, bound, rng):
    return [[1 + rng.next() % bound
             for _ in range(cols)]
            for _ in range(rows)]


def main():
    cases = [[[1]], [[2]], [[1,2,3]], [[2,4,6]], [[2,3],[3,5]], [[6,10,15],[6,10,15]], [[1,1],[1,1]], [[2,2],[3,3]], [[2,4],[4,8]], [[6],[10],[15]], [[6,35],[10,21],[15,14]], [[30,42],[30,42],[30,42]], [[7,11,13],[7,11,13]], [[12,18],[20,30],[35,49]], [[150,149],[150,149]], [[2,3,5,7],[11,13,17,19]], [[4,6,8,9],[6,10,15,21],[35,49,77,91]], [[1,150],[150,150]], [[9,25],[27,49],[81,121]], [[2],[3],[5],[7],[11]], [[2],[4],[8],[16]], [[6,6,6],[10,10],[15,15,15,15]]]
    print(" ".join(
        str(count_coprime(c))
        for c in cases))
    rng = Lcg(3725)
    big = 0
    for _ in range(200):
        mat = gen_mat(4, 6, 30, rng)
        big = fold(big, count_coprime(mat))
    print(f"big case: checksum {big}")
    rng = Lcg(3725)
    check = 0
    for _ in range(1000):
        rows = 1 + rng.next() % 6
        cols = 1 + rng.next() % 4
        mat = gen_mat(rows, cols, 12, rng)
        check = fold(check,
                     count_coprime(mat))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
