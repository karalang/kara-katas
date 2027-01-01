# Bench for LeetCode #3723: the star
# arm on 300 cases generated in the
# loop, each num in 2000..8000 then sum
# in 1..30000, from the LCG seeded 3723
# (state = (state * 1103515245 + 12345)
# % 2147483648, draw = state / 65536),
# continuing across cases. Each case
# builds the count-form answer (9s, at
# most one partial digit, zeros, or ""
# when sum > 9 * num); generation is
# inside the timed region for every
# implementation. The sink folds each
# answer string with fold_str
# (fold(check, len), then fold(acc,
# code) per character, fold(c, v) =
# (c * 131 + v) % 1000000007) and prints
# "300 cases: checksum N".



def maximize_sum_of_squares_of_digits(num, total):
    if total < 0 or total > 9 * num:
        return ""
    nines, rem = divmod(total, 9)
    zeros = num - nines
    out = "9" * nines
    if rem > 0:
        out += str(rem)
        zeros -= 1
    return out + "0" * zeros


def main():
    seed = 3723
    check = 0
    for _ in range(300):
        seed = (seed * 1103515245
                + 12345) % 2147483648
        num = 2000 + seed // 65536 % 6001
        seed = (seed * 1103515245
                + 12345) % 2147483648
        total = 1 + seed // 65536 % 30000
        ans = maximize_sum_of_squares_of_digits(
            num, total)
        check = (check * 131 + len(ans)) % 1000000007
        for c in ans:
            check = (check * 131 + ord(c)) % 1000000007
    print(f"300 cases: checksum {check}")


if __name__ == "__main__":
    main()
