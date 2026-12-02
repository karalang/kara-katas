# LeetCode #2910: Minimum Number of Groups to Create a Valid Assignment --
# the bench's Python mirror (see groups.kara).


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


def main():
    seed = 2910

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 100, 3, 100000
    cases = []
    for _ in range(count):
        values = 1 + next_random() % 1000
        balls = []
        for _ in range(n):
            r = next_random() % values
            balls.append((r * r // values) * 7919 % 1000000000 + 1)
        cases.append(balls)
    total = 0
    check = 0
    for rnd in range(rounds):
        for balls in cases:
            groups = min_groups_for_valid_assignment(balls)
            total += groups
            check = (check * 31 + groups + rnd) % 1000000007
    print(f"{count} cases of {n}, {rounds} rounds: groups total {total}, checksum {check}")


main()
