# LeetCode #3139 -- the ★ arm's mirror: every final value t from the
# maximum to twice it is priced, pairs as many as the widest share
# allows, when pairs pay off at all.


def cost_at(t, n, low, deficit, cost1, cost2):
    total = deficit + n * t
    widest = t - low
    if 2 * widest > total:
        pairs = total - widest
        return pairs * cost2 + (widest - pairs) * cost1
    return total // 2 * cost2 + total % 2 * cost1


def min_cost_to_equalize_array(nums, cost1, cost2):
    m = 1000000007
    n = len(nums)
    high = max(nums)
    low = min(nums)
    deficit = -sum(nums)
    if n <= 2 or 2 * cost1 <= cost2:
        return (deficit + n * high) % m * cost1 % m
    best = min(cost_at(t, n, low, deficit, cost1, cost2) for t in range(high, 2 * high + 1))
    return best % m


seed = 3139


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(top):
    a = next_random()
    b = next_random()
    return 1 + (a * 32768 + b) % top


def main():
    spreads = [10, 100, 1000, 10000, 100000, 1000000]
    cases = []
    for spread in spreads:
        nums = [1000000 - draw(spread) + 1 for _ in range(100000)]
        cost1 = draw(1000000)
        cost2 = cost1 + draw(cost1) - 1
        cases.append((nums, cost1, cost2))
    check = 0
    for _ in range(3):
        for nums, cost1, cost2 in cases:
            check = (check * 31 + min_cost_to_equalize_array(nums, cost1, cost2)) % 1000000007
    print(f"6 arrays of 100000 values, 3 rounds: checksum {check}")


main()
