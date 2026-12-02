# LeetCode #3028: Ant on the Boundary -- the Python mirror of ant.kara:
# the ant's place kept as a running sum, and a return counted whenever a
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
    first = return_to_boundary_count([2, 3, -5])
    second = return_to_boundary_count([3, 2, -3, -4])
    print(f"{first} {second}")
    swing = [10 if i % 2 == 0 else -10 for i in range(100)]
    out_back = [1 if i < 50 else -1 for i in range(100)]
    print(f"{return_to_boundary_count(swing)} {return_to_boundary_count(out_back)}")
    seed = 3028

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = 0
    check = 0
    for _ in range(20000):
        reach = [1, 3, 10][nr() % 3]
        n = 1 + nr() % 100
        nums = []
        for _ in range(n):
            step = 1 + nr() % reach
            nums.append(step if nr() % 2 == 0 else -step)
        returns = return_to_boundary_count(nums)
        total += returns
        check = (check * 31 + returns) % 1000000007
    print(f"20000 random walks: {total} returns, checksum {check}")


main()
