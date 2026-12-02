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
    print(f"{min_cost_to_equalize_array([4, 1], 5, 2)} {min_cost_to_equalize_array([2, 3, 3, 3, 5], 2, 1)} {min_cost_to_equalize_array([3, 5, 3], 1, 3)}")
    wide = []
    for spread in [1000000, 1000, 10]:
        nums = [1000000 - draw(spread) + 1 for _ in range(100000)]
        cost1 = draw(1000000)
        cost2 = draw(1000000)
        wide.append(min_cost_to_equalize_array(nums, cost1, cost2))
    print(f"{wide[0]} {wide[1]} {wide[2]}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        nums = [1 + next_random() % 20 for _ in range(n)]
        cost1 = 1 + next_random() % 10
        cost2 = 1 + next_random() % 10
        check = (check * 31 + min_cost_to_equalize_array(nums, cost1, cost2)) % 1000000007
    print(f"3000 random arrays: checksum {check}")


main()
