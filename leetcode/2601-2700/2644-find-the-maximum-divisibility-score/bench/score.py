# LeetCode #2644: Find the Maximum Divisibility Score -- the ★ arm in
# Python, benched: each divisor's score counted over the numbers, a
# divisor kept when its score is larger, or equal and the divisor
# smaller, and the same workload as score.kara.

seed = 2644


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def number():
    hi = next_random()
    return (hi * 32768 + next_random()) % 1000000000 + 1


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


def main():
    n = 1000
    nums = [number() for _ in range(n)]
    divisors = [next_random() % 200 + 2 for _ in range(n)]
    check = 0
    for p in range(200):
        for _ in range(10):
            i = next_random() % n
            nums[i] = number()
            j = next_random() % n
            divisors[j] = next_random() % 200 + 2
        a = max_div_score(nums, divisors)
        check = (check * 1009 + a + p) % 1000000007
    print(f"200 passes over 1000 numbers and 1000 divisors: checksum {check}")


main()
