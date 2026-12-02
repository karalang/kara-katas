# LeetCode #2652: Sum Multiples -- Python mirror of the ★ arm: every
# number from 1 to n, added when 3, 5 or 7 divides it.


def sum_of_multiples(n):
    total = 0
    for k in range(1, n + 1):
        if k % 3 == 0 or k % 5 == 0 or k % 7 == 0:
            total += k
    return total


def main():
    for n in [7, 10, 9, 2, 3, 105, 1000]:
        print(f"{n} -> {sum_of_multiples(n)}")
    total = check = 0
    for n in range(1, 1001):
        a = sum_of_multiples(n)
        total += a
        check = (check * 1009 + a) % 1000000007
    print(f"n from 1 to 1000: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
