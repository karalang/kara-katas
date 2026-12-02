# LeetCode #3024: Type of Triangle -- the bench twin of triangle.kara:
# the sides sorted, no triangle when the two shorter ones reach no
# further than the longest, then the kind read off the sorted sides.


def triangle_type(nums):
    sides = sorted(nums)
    if sides[0] + sides[1] <= sides[2]:
        return "none"
    if sides[0] == sides[2]:
        return "equilateral"
    elif sides[0] == sides[1] or sides[1] == sides[2]:
        return "isosceles"
    else:
        return "scalene"


def main():
    count, rounds = 200000, 10
    seed = 3024

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        top = [3, 10, 100][nr() % 3]
        cases.append([1 + nr() % top for _ in range(3)])
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + len(triangle_type(nums)) + rnd) % 1000000007
    print(f"{count} triples, {rounds} rounds: checksum {check}")


main()
