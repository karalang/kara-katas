# Bench for LeetCode #3726: the star
# arm on 100000 cases generated in
# the loop, each a 15-digit n (first
# digit 1..9, each later digit zero
# with probability 1/4 in the draw,
# else 1..9), from the LCG seeded
# 3726 (state = (state * 1103515245 +
# 12345) % 2147483648, draw = state /
# 65536), continuing across cases.
# Each case runs the string filter:
# render n, keep non-'0' characters,
# parse back; generation is inside
# the timed region for every
# implementation. The sink folds each
# answer with fold(check, ans) =
# ((check * 131 + ans) % 1000000007 +
# 1000000007) % 1000000007 and prints
# "100000 cases: checksum N".



def remove_zeros(n):
    kept = "".join(
        c for c in str(n) if c != "0")
    return int(kept)


def main():
    seed = 3726
    check = 0
    for _ in range(100000):
        seed = (seed * 1103515245
                + 12345) % 2147483648
        n = 1 + seed // 65536 % 9
        for _t in range(1, 15):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            r = seed // 65536
            d = 0 if r % 4 == 0 else 1 + r % 9
            n = n * 10 + d
        check = ((check * 131
                  + remove_zeros(n))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"100000 cases: checksum {check}")


if __name__ == "__main__":
    main()
