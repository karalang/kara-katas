# LeetCode #2654: Minimum Number of Operations to Make All Array Elements
# Equal to 1 -- Python mirror of the ★ arm. With c ones already there,
# each other number takes one step from a neighbouring 1: n - c. With
# none, the shortest stretch whose gcd is 1, of length L, makes a first 1
# in L - 1 steps, and the rest take n - 1 more; with no such stretch, -1.


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def min_operations(nums):
    n = len(nums)
    ones = nums.count(1)
    if ones > 0:
        return n - ones
    best = n + 1
    for i in range(n):
        g = nums[i]
        for j in range(i + 1, n):
            g = gcd(g, nums[j])
            if g == 1:
                best = min(best, j - i + 1)
                break
    return -1 if best > n else best - 1 + n - 1


class Rng:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def show(v):
    return "[" + ", ".join(str(a) for a in v) + "]"


def main():
    fixed = [[2, 6, 3, 4], [2, 10, 6, 14], [1], [1, 1, 4], [6, 10, 15], [7], [3, 5]]
    for nums in fixed:
        print(f"{show(nums)} -> {min_operations(nums)}")
    rng = Rng(2654)
    for count, most in [(2000, 8), (3, 50)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else rng.next() % most + 1
            nums = []
            for _ in range(n):
                if count == 3:
                    hi = rng.next()
                    nums.append(30 * ((hi * 32768 + rng.next()) % 33333 + 1))
                else:
                    nums.append(rng.next() % 30 + 1)
            if count == 3:
                start = rng.next() % (n - 5)
                for i in range(start, start + 5):
                    d = [6, 10, 15, 6, 10][i - start]
                    hi = rng.next()
                    nums[i] = d * ((hi * 32768 + rng.next()) % (1000000 // d) + 1)
            a = min_operations(nums)
            total += a
            check = (check * 1009 + a + 1) % 1000000007
        print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
