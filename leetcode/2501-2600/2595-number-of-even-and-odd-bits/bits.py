# LeetCode #2595: Number of Even and Odd Bits -- Python mirror of the ★
# arm (bits.kara): the bits of n walked from the lowest, the index
# flipping between even and odd at each step.


def even_odd_bit(n):
    counts = [0, 0]
    index = 0
    while n > 0:
        counts[index] += n & 1
        n >>= 1
        index ^= 1
    return counts


# ---- test harness ---------------------------------------------------------

def show(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


def main():
    for n in [17, 2, 1, 1000, 1023, 682]:
        print(f"{n} -> {show(even_odd_bit(n))}")
    evens = odds = check = 0
    for n in range(1, 1001):
        a = even_odd_bit(n)
        evens += a[0]
        odds += a[1]
        check = (check * 31 + a[0] * 11 + a[1]) % 1000000007
    print(f"n from 1 to 1000: {evens} even bits, {odds} odd bits, checksum {check}")


main()
