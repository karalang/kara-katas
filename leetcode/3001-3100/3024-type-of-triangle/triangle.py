# LeetCode #3024: Type of Triangle -- the Python mirror of
# triangle.kara: the sides sorted, no triangle when the two shorter ones
# reach no further than the longest, then the kind read off the sorted
# sides.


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


def kind_code(kind):
    return {"equilateral": 1, "isosceles": 2, "scalene": 3, "none": 4}.get(kind, 0)


def main():
    print(f"{triangle_type([3, 3, 3])} {triangle_type([3, 4, 5])}")
    counts = [0, 0, 0, 0, 0]
    for a in range(1, 41):
        for b in range(1, 41):
            for c in range(1, 41):
                counts[kind_code(triangle_type([a, b, c]))] += 1
    print(f"{counts[1]} {counts[2]} {counts[3]} {counts[4]}")
    seed = 3024

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    check = 0
    triangles = 0
    for _ in range(20000):
        top = [3, 10, 100][nr() % 3]
        nums = [1 + nr() % top for _ in range(3)]
        code = kind_code(triangle_type(nums))
        if code < 4:
            triangles += 1
        check = (check * 31 + code) % 1000000007
    print(f"20000 random triples: {triangles} triangles, checksum {check}")


main()
