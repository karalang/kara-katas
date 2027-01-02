# Bench for LeetCode #3732: the star arm on 5000
# cases generated in the loop, each 512 values
# in -100000..100000 from the LCG seeded 3732
# (state = (state * 1103515245 + 12345) %
# 2147483648, draw = state / 65536; two draws a,
# b per value, value = (a * 32768 + b) % 200001
# - 100000), continuing across cases. Each case
# keeps the two largest absolute values in one
# pass and multiplies them by 100000; generation
# is inside the timed region for every
# implementation. The sink folds each answer
# with fold(check, ans) = ((check * 131 + ans) %
# 1000000007 + 1000000007) % 1000000007 and
# prints "5000 cases: checksum N".



def max_product(nums):
    if len(nums) < 3:
        return 0
    top = second = 0
    for v in nums:
        x = abs(v)
        if x > top:
            second, top = top, x
        elif x > second:
            second = x
    return top * second * 100000


def main():
    seed = 3732
    check = 0
    for _ in range(5000):
        nums = []
        for _t in range(512):
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            a = seed // 65536
            seed = (seed * 1103515245
                    + 12345) % 2147483648
            b = seed // 65536
            nums.append((a * 32768 + b) % 200001
                        - 100000)
        check = ((check * 131
                  + max_product(nums))
                 % 1000000007
                 + 1000000007) % 1000000007
    print(f"5000 cases: checksum {check}")


if __name__ == "__main__":
    main()
