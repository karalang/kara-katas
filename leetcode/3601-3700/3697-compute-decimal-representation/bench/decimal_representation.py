# Bench for LeetCode #3697: the star arm on
# 500000 cases generated in the loop. The
# LCG seeded 3697 -- state = (state *
# 1103515245 + 12345) % 2147483648, draw =
# state / 65536 -- continues across cases,
# and each case combines two draws as n = 1
# + (d1 * 32768 + d2) % 1000000000, so n
# ranges over the constraint span toward the
# 10^9 ceiling and most cases are nine-digit
# numbers with a mix of zero and non-zero
# digits. Each case peels digits from the
# right, pushes digit * place for each
# non-zero digit, and reverses into
# descending order; generation is inside the
# timed region for every implementation. The
# sink folds the answer length and then each
# component in order with fold(check, v) =
# (check * 131 + v) % 1000000007, and prints
# "500000 cases: checksum N".


def decimal_representation(n):
    ans = []
    place = 1
    while n > 0:
        digit = n % 10
        if digit != 0:
            ans.append(digit * place)
        n //= 10
        place *= 10
    ans.reverse()
    return ans


def main():
    state = 3697
    check = 0
    for _ in range(500000):
        state = (state * 1103515245
                 + 12345) % 2147483648
        d1 = state // 65536
        state = (state * 1103515245
                 + 12345) % 2147483648
        d2 = state // 65536
        n = 1 + (d1 * 32768 + d2) % 1000000000
        ans = decimal_representation(n)
        check = (check * 131 + len(ans)) \
            % 1000000007
        for x in ans:
            check = (check * 131 + x) \
                % 1000000007
    print(f"500000 cases: checksum {check}")


if __name__ == "__main__":
    main()
