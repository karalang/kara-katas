# LeetCode #3145 -- the ★ arm's mirror: a product of powers of two is 2
# to the sum of their exponents; the sum over the first k elements comes
# from the numbers below n, found by binary search on their set bits,
# plus the lowest bits of n itself.


def below(n):
    bits = 0
    positions = 0
    for b in range(50):
        run = 1 << b
        count = (n >> (b + 1)) * run + max(n % (2 * run) - run, 0)
        bits += count
        positions += count * b
    return bits, positions


def exponent_sum(k):
    low, high = 0, 1 << 50
    while low < high:
        mid = (low + high + 1) // 2
        if below(mid)[0] <= k:
            low = mid
        else:
            high = mid - 1
    bits, total = below(low)
    left = k - bits
    b = 0
    while left > 0:
        if (low >> b) & 1 == 1:
            total += b
            left -= 1
        b += 1
    return total


def power_of_two(exponent, modulus):
    result = 1 % modulus
    base = 2 % modulus
    e = exponent
    while e > 0:
        if e % 2 == 1:
            result = result * base % modulus
        base = base * base % modulus
        e //= 2
    return result


def find_products_of_elements(queries):
    return [power_of_two(exponent_sum(q[1] + 1) - exponent_sum(q[0]), q[2]) for q in queries]


seed = 3145


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(top):
    value = 0
    for _ in range(4):
        value = value * 32768 + next_random()
    return value % top


def main():
    far = 1000000000000000
    batches = []
    for _ in range(4):
        queries = []
        for _ in range(500):
            start = draw(far + 1)
            end = min(start + draw(far), far)
            queries.append([start, end, 1 + draw(100000)])
        batches.append(queries)
    check = 0
    for _ in range(2):
        for queries in batches:
            for a in find_products_of_elements(queries):
                check = (check * 31 + a) % 1000000007
    print(f"4 batches of 500 queries, 2 rounds: checksum {check}")


main()
