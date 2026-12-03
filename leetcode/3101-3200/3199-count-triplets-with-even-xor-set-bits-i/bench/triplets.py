# Mirror of triplets.kara (the ★ arm) and its bench.


def split(values):
    odd = sum(1 for v in values if bin(v).count("1") % 2 == 1)
    return len(values) - odd, odd


def triplet_count(a, b, c):
    a_even, a_odd = split(a)
    b_even, b_odd = split(b)
    c_even, c_odd = split(c)
    return a_even * b_even * c_even + a_even * b_odd * c_odd + a_odd * b_even * c_odd + a_odd * b_odd * c_even


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3199]
    triples = []
    for _ in range(2000):
        a = [next_random(seed) % 101 for _ in range(100)]
        b = [next_random(seed) % 101 for _ in range(100)]
        c = [next_random(seed) % 101 for _ in range(100)]
        triples.append((a, b, c))
    total = 0
    check = 0
    for _ in range(60):
        for a, b, c in triples:
            count = triplet_count(a, b, c)
            total += count
            check = (check * 31 + count) % 1000000007
    print(f"2000 triples of 100 values, 60 rounds: count sum {total}, checksum {check}")


main()
