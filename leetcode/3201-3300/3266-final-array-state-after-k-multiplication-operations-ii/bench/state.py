# LeetCode #3266 -- the bench, in Python: the same two phases as
# state.kara, a heap of (value, index) while the smallest times the
# multiplier stays within the largest starting value, then the k left
# shared round-robin over the sorted values, with fast powers mod
# 10^9 + 7.
import heapq

MOD = 1000000007


def power(base, exponent):
    result = 1
    b = base % MOD
    e = exponent
    while e > 0:
        if e % 2 == 1:
            result = result * b % MOD
        b = b * b % MOD
        e //= 2
    return result


def get_final_state(nums, k, multiplier):
    if multiplier == 1:
        return list(nums)
    n = len(nums)
    top = max(nums)
    queue = []
    for i, v in enumerate(nums):
        heapq.heappush(queue, (v, i))
    left = k
    while left > 0:
        v, i = queue[0]
        if v * multiplier > top:
            break
        heapq.heappop(queue)
        heapq.heappush(queue, (v * multiplier, i))
        left -= 1
    order = sorted(queue)
    state = [0] * n
    for rank, (v, i) in enumerate(order):
        times = left // n + (1 if rank < left % n else 0)
        state[i] = v % MOD * power(multiplier, times) % MOD
    return state


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 100 arrays of 5000 values from 1 to 10^9, spread over every order of
    # magnitude so that the first phase runs long, each with k = 10^9 and
    # a multiplier of 2 or 3, all drawn before any is answered
    seed = [3266]
    cases = []
    for _ in range(100):
        nums = []
        for _ in range(5000):
            a = next_random(seed)
            b = next_random(seed)
            digits = 1 + next_random(seed) % 9
            bound = 1
            for _ in range(digits):
                bound *= 10
            nums.append(1 + (a * 32768 + b) % bound)
        cases.append((nums, 2 + next_random(seed) % 2))
    total = 0
    check = 0
    for nums, multiplier in cases:
        for x in get_final_state(nums, 1000000000, multiplier):
            total += x
            check = (check * 31 + x) % 1000000007
    print(f"100 arrays of 5000 values, k = 10^9: value sum {total}, checksum {check}")


main()
