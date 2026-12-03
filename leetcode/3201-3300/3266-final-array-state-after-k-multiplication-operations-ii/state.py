# LeetCode #3266 -- Python mirror of state.kara: a heap of (value,
# index) runs the operations while the smallest times the multiplier
# stays within the largest starting value; the k left go round-robin
# over the sorted values, raised by fast powers mod 10^9 + 7.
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def fold(v):
    h = 0
    for x in v:
        h = (h * 31 + x) % 1000000007
    return h


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(show(get_final_state([2, 1, 3, 5, 6], 5, 2)))
    print(show(get_final_state([100000, 2000], 2, 1000000)))
    print(show(get_final_state([3, 1, 2], 1000000000, 1)))
    print(show(get_final_state([1, 2, 3], 1000000000, 2)))
    print(show(get_final_state([4, 4, 2, 2], 7, 2)))
    seed = [3266]
    random = []
    for _ in range(10000):
        a = next_random(seed)
        b = next_random(seed)
        random.append(1 + (a * 32768 + b) % 1000000000)
    equal = [999999999] * 10000
    results = [
        fold(get_final_state(random, 1000000000, 2)),
        fold(get_final_state(random, 1000000000, 1000000)),
        fold(get_final_state(random, 5000, 3)),
        fold(get_final_state(equal, 999999999, 7)),
    ]
    print(show(results))
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 20
        nums = [1 + next_random(seed) % 50 for _ in range(n)]
        k = 1 + next_random(seed) % 60
        multiplier = 1 + next_random(seed) % 4
        check = (check * 31 + fold(get_final_state(nums, k, multiplier))) % 1000000007
    print(f"3000 random arrays: checksum {check}")


main()
