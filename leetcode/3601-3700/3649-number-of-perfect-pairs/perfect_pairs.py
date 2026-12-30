# LeetCode #3649 mirror of star arm.
def perfect_pairs(nums):
    mags = sorted(abs(v) for v in nums)
    ans = 0
    right = 0
    for i, x in enumerate(mags):
        right = max(right, i + 1)
        while right < len(mags) and mags[right] <= 2 * x:
            right += 1
        ans += right - i - 1
    return ans

def fold(check, got):
    return (check * 131 + got) % 1000000007

class Lcg:
    def __init__(self, seed): self.seed = seed
    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536

def random_case(rng):
    n = 2 + rng.next() % 40
    return [rng.next() % 2001 - 1000 for _ in range(n)]

def constructed_case(x, y, z):
    return [(i * (3 + z) + x * 7 - y * 5 + 200) % 97 - 48 for i in range(6 + x + y)]

def main():
    cases = [[0,1,2,3],[-3,2,-1,4],[1,10,100,1000],[0,0],[0,5],[5,5],
             [-5,5],[1,2],[1,3],[2,4,8],[3,5,9],[-1,-2,-4,-8],
             [1000000000,-1000000000,500000000],[7],[0,0,0,1,2],
             [4,1,7,2,9,3],[-6,3,12,-3,6],[10,11,19,20,21],[1,1,2,2,4,4]]
    print(" ".join(str(perfect_pairs(c)) for c in cases))
    big = 0
    for x in range(5):
        for y in range(5):
            for z in range(5):
                big = fold(big, perfect_pairs(constructed_case(x, y, z)))
    print(f"big case: checksum {big}")
    rng = Lcg(3649)
    check = 0
    for _ in range(1000):
        check = fold(check, perfect_pairs(random_case(rng)))
    print(f"1000 random cases: checksum {check}")

if __name__ == "__main__":
    main()
