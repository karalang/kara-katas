# LeetCode #3099 -- the ★ arm's mirror: the digits peeled off with % 10
# and // 10 and summed, then x tested against the sum.


def sum_of_the_digits_of_harshad_number(x):
    digits = 0
    rest = x
    while rest > 0:
        digits += rest % 10
        rest //= 10
    return digits if x % digits == 0 else -1


def main():
    print(f"{sum_of_the_digits_of_harshad_number(18)} {sum_of_the_digits_of_harshad_number(23)}")
    small = [sum_of_the_digits_of_harshad_number(x) for x in range(1, 101)]
    harshad = sum(1 for a in small if a > 0)
    small_sum = sum(a for a in small if a > 0)
    print(f"{harshad} Harshad numbers up to 100, digit sums adding to {small_sum}")
    total = 0
    check = 0
    for x in range(1, 300001):
        answer = sum_of_the_digits_of_harshad_number(x)
        total += answer
        check = (check * 31 + answer + 1) % 1000000007
    print(f"1 to 300000: answer sum {total}, checksum {check}")


main()
