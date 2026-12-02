# LeetCode #3099 bench -- the ★ arm's mirror: the digits peeled off with
# % 10 and // 10 and summed, then x tested against the sum.


def sum_of_the_digits_of_harshad_number(x):
    digits = 0
    rest = x
    while rest > 0:
        digits += rest % 10
        rest //= 10
    return digits if x % digits == 0 else -1


def main():
    limit = 8000000
    total = 0
    check = 0
    for x in range(1, limit + 1):
        answer = sum_of_the_digits_of_harshad_number(x)
        total += answer
        check = (check * 31 + answer + 1) % 1000000007
    print(f"1 to {limit}: answer sum {total}, checksum {check}")


main()
