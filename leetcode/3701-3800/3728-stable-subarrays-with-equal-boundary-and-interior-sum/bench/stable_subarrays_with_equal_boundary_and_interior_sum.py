# Bench for LeetCode #3728: the star
# arm on 5000 cases generated in the
# loop, each a length-200 capacity
# with values -3..3 (draw % 7 - 3),
# from the LCG seeded 3728 (state =
# (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536),
# continuing across cases. Each case
# runs the prefix-sum plus delayed-
# insert hash map count; generation
# is inside the timed region for
# every implementation. The sink
# folds each answer with
# fold(check, ans) = ((check * 131 +
# ans) % 1000000007 + 1000000007) %
# 1000000007 and prints "5000 cases:
# checksum N".



def count_stable_subarrays(capacity):
    pref = [0]
    for x in capacity:
        pref.append(pref[-1] + x)
    counts = {}
    ans = 0
    for r in range(len(capacity)):
        if r >= 2:
            l = r - 2
            key = (capacity[l],
                   capacity[l] + pref[l + 1])
            counts[key] = counts.get(key, 0) + 1
        ans += counts.get(
            (capacity[r], pref[r]), 0)
    return ans


def main():
    seed = 3728
    check = 0
    for _ in range(5000):
        capacity = []
        for _t in range(200):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            capacity.append(
                seed // 65536 % 7 - 3)
        check = ((check * 131
                  + count_stable_subarrays(
                      capacity))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"5000 cases: checksum {check}")


if __name__ == "__main__":
    main()
