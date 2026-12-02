# LeetCode #2910: Minimum Number of Groups to Create a Valid Assignment --
# the Python mirror of the ★ arm (groups.kara): each k from the smallest
# count down, each count split into ceil(f / (k + 1)) groups.


def min_groups_for_valid_assignment(balls):
    count = {}
    for b in balls:
        count[b] = count.get(b, 0) + 1
    smallest = min(count.values())
    for k in range(smallest, 0, -1):
        groups = 0
        for f in count.values():
            g = (f + k) // (k + 1)
            if g * k > f:
                break
            groups += g
        else:
            return groups
    return 0


seed = 2910


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{min_groups_for_valid_assignment([3, 2, 3, 2, 3])} {min_groups_for_valid_assignment([10, 10, 10, 3, 1, 1])}")
    same = [7] * 100000
    distinct = [i * 10000 for i in range(100000)]
    print(f"{min_groups_for_valid_assignment(same)} {min_groups_for_valid_assignment(distinct)}")
    total = check = 0
    for c in range(3005):
        n = 1 + next_random() % 1000 if c < 3000 else 100000
        values = 1 + next_random() % min(n, 300)
        nums = []
        for _ in range(n):
            r = next_random() % values
            nums.append((r * r // values) * 7919 % 1000000000 + 1)
        groups = min_groups_for_valid_assignment(nums)
        total += groups
        check = (check * 31 + groups) % 1000000007
    print(f"3005 random cases: groups total {total}, checksum {check}")


main()
