# LeetCode #2644: Find the Maximum Divisibility Score -- Python mirror of
# the ★ arm. Each divisor's score is the count of numbers it divides, and
# a divisor is kept when its score is larger, or equal and the divisor
# smaller.


def max_div_score(nums, divisors):
    best_d, best = divisors[0], -1
    for d in divisors:
        score = 0
        for x in nums:
            if x % d == 0:
                score += 1
        if score > best or (score == best and d < best_d):
            best_d, best = d, score
    return best_d


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


class Rng:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245 + 12345) % 2147483648
        return self.seed // 65536


def main():
    fixed = [
        ([2, 9, 15, 50], [5, 3, 7, 2]),
        ([4, 7, 9, 3, 9], [5, 2, 3]),
        ([20, 14, 21, 10], [10, 16, 20]),
        ([3], [5, 4]),
        ([6, 12], [6, 6, 4]),
        ([1000000000], [1000000000, 7]),
        ([5, 7, 11], [5, 1, 7]),
    ]
    for nums, divisors in fixed:
        print(f"{show(nums)} {show(divisors)} -> {max_div_score(nums, divisors)}")
    rng = Rng(2644)
    for count, most in [(2000, 8), (3, 300)]:
        total = check = 0
        for _ in range(count):
            n = most if count == 3 else rng.next() % most + 1
            k = most if count == 3 else rng.next() % most + 1
            nums = []
            for _ in range(n):
                if count == 3:
                    hi = rng.next()
                    nums.append((hi * 32768 + rng.next()) % 1000000000 + 1)
                else:
                    nums.append(rng.next() % 60 + 1)
            divisors = [rng.next() % (200 if count == 3 else 12) + (2 if count == 3 else 1) for _ in range(k)]
            a = max_div_score(nums, divisors)
            total += a
            check = (check * 1009 + a) % 1000000007
        print(f"{count} problems of up to {most} numbers: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
