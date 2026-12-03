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


def main():
    seed = [3224]
    arrays = []
    for _ in range(10):
        nums = [draw(100000, seed) for _ in range(100000)]
        for i in range(25000):
            nums[99999 - 2 * i] = min(nums[2 * i] + next_random(seed) % 50, 100000)
        arrays.append(nums)
    total = 0
    check = 0
    for _ in range(15):
        for nums in arrays:
            changes = min_changes(nums, 100000)
            total += changes
            check = (check * 31 + changes) % 1000000007
    print(f"10 arrays of 100000 values, 15 rounds: change sum {total}, checksum {check}")


main()
