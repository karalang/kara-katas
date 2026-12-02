# LeetCode #2585: Number of Ways to Earn Points -- Python mirror of the ★
# arm (ways.kara): a bounded knapsack over the marks, each type folded in
# by walking the totals downward.

MOD = 1000000007


def ways_to_reach_target(target, types):
    ways = [0] * (target + 1)
    ways[0] = 1
    for count, marks in types:
        for t in range(target, 0, -1):
            j = 1
            while j <= count and j * marks <= t:
                ways[t] = (ways[t] + ways[t - j * marks]) % MOD
                j += 1
    return ways[target]


# ---- test harness ---------------------------------------------------------

seed = 2585


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    fixed = [
        (6, [(6, 1), (3, 2), (2, 3)]),
        (5, [(50, 1), (50, 2), (50, 5)]),
        (18, [(6, 1), (3, 2), (2, 3)]),
        (1, [(1, 2)]),
        (50, [(1, 50)]),
        (10, [(10, 1), (5, 2), (3, 3)]),
    ]
    for target, types in fixed:
        print(f"target = {target}, types = {types} -> {ways_to_reach_target(target, types)}")
    every = [(50, m) for m in range(1, 51)]
    ones = [(50, 1) for _ in range(50)]
    print(f"50 types of every mark, 1000 marks -> {ways_to_reach_target(1000, every)}")
    print(f"50 types of 1 mark, 1000 marks -> {ways_to_reach_target(1000, ones)}")
    for count, most_types, most_count, most_marks, most_target in [(2000, 6, 5, 10, 40), (20, 12, 30, 50, 1000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % most_types + 1
            types = []
            for _ in range(n):
                c = next_random() % most_count + 1
                types.append((c, next_random() % most_marks + 1))
            target = next_random() % most_target + 1
            ways = ways_to_reach_target(target, types)
            total += ways
            check = (check * 31 + ways) % 1000000007
        print(f"{count} sets of up to {most_types} types, targets to {most_target}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
