# Bench for LeetCode #3730: the star
# arm on 5000 cases generated in the
# loop, each 128 block heights in
# 1..100000, from the LCG seeded 3730
# (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state /
# 65536), continuing across cases.
# Each case sorts a copy and
# alternates largest/smallest
# remaining from the ground;
# generation is inside the timed
# region for every implementation. The
# sink folds each answer with
# fold(check, ans) = ((check * 131 +
# ans) % 1000000007 + 1000000007) %
# 1000000007 and prints "5000 cases:
# checksum N".



def max_calories_burnt(heights):
    a = sorted(heights)
    lo, hi = 0, len(a) - 1
    prev, total, take_max = 0, 0, True
    while lo <= hi:
        if take_max:
            cur = a[hi]
            hi -= 1
        else:
            cur = a[lo]
            lo += 1
        total += (prev - cur) ** 2
        prev, take_max = cur, not take_max
    return total


def main():
    seed = 3730
    check = 0
    for _ in range(5000):
        heights = []
        for _t in range(128):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            heights.append(
                1 + seed // 65536 % 100000)
        check = ((check * 131
                  + max_calories_burnt(heights))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"5000 cases: checksum {check}")


if __name__ == "__main__":
    main()
