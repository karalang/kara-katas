# LeetCode #3224 -- a difference array over the target gap X. A pair
# (a, b) with a <= b costs nothing when X = b - a; one change reaches
# any X up to max(b, k - a); past that it needs two. Each pair adds its
# cost over the X axis as four steps, and a running sum over 0..k finds
# the cheapest X. O(n + k)


def min_changes(nums, k):
    n = len(nums)
    steps = [0] * (k + 2)
    for i in range(n // 2):
        low = min(nums[i], nums[n - 1 - i])
        high = max(nums[i], nums[n - 1 - i])
        gap = high - low
        reach = max(high, k - low)
        steps[0] += 1
        steps[gap] -= 1
        steps[gap + 1] += 1
        steps[reach + 1] += 1
    best = n
    cost = 0
    for x in range(k + 1):
        cost += steps[x]
        best = min(best, cost)
    return best


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(top, seed):
    a = next_random(seed)
    return (a * 32768 + next_random(seed)) % (top + 1)


def values(count, k, seed):
    return [draw(k, seed) for _ in range(count)]


def main():
    cases = [
        ([1, 0, 1, 2, 4, 3], 4),
        ([0, 1, 2, 3, 3, 6, 5, 4], 6),
        ([0, 0], 0),
        ([0, 9], 9),
        ([0, 3, 2, 3], 3),
        ([4, 1, 7, 7, 1, 4], 7),
    ]
    answers = [min_changes(nums, k) for nums, k in cases]
    print("[" + ", ".join(map(str, answers)) + "]")
    seed = [3224]
    random = values(100000, 100000, seed)
    same = [77777] * 100000
    spread = [0] * 100000
    for i in range(50000):
        spread[99999 - i] = 100000 - i
    print(f"[{min_changes(random, 100000)}, {min_changes(same, 100000)}, {min_changes(spread, 100000)}]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 2 * (1 + next_random(seed) % 10)
        k = next_random(seed) % 21
        nums = values(n, k, seed)
        changes = min_changes(nums, k)
        total += changes
        check = (check * 31 + changes * n + k) % 1000000007
    print(f"3000 random arrays: change sum {total}, checksum {check}")


main()
