# LeetCode #2595: Number of Even and Odd Bits -- the ★ arm in Python,
# benched: the same bit walk and the same workload as bits.kara.

def even_odd_bit(n):
    counts = [0, 0]
    rest = n
    index = 0
    while rest > 0:
        counts[index] += rest & 1
        rest >>= 1
        index ^= 1
    return counts


def main():
    check = 0
    for sweep in range(20000):
        for n in range(1, 1001):
            answer = even_odd_bit(n)
            check = (check * 31 + answer[0] * 11 + answer[1] + sweep) % 1000000007
    print(f"20000 sweeps over 1000 n: checksum {check}")


main()
