# LeetCode #3028: Ant on the Boundary -- the bench twin of ant.kara: the
# ant's place kept as a running sum, and a return counted whenever a
# whole move ends on the boundary.


def return_to_boundary_count(nums):
    place = 0
    returns = 0
    for step in nums:
        place += step
        if place == 0:
            returns += 1
    return returns


def main():
    count, n, rounds = 100000, 100, 20
    seed = 3028

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        nums = []
        for _ in range(n):
            step = 1 + nr() % 3
            nums.append(step if nr() % 2 == 0 else -step)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + return_to_boundary_count(nums) + rnd) % 1000000007
    print(f"{count} walks of {n} steps, {rounds} rounds: checksum {check}")


main()
