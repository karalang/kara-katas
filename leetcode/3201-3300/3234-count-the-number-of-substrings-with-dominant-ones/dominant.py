# LeetCode #3234 -- a substring with z zeros needs at least z * z ones,
# so z * z + z <= n and no start has to look past about sqrt(n) zeros.
# From each start, the ends with exactly z zeros form one stretch
# between two zeros, and those long enough, z * z + z or more, all
# count. O(n sqrt(n))


def number_of_substrings(s):
    n = len(s)
    zeros = [i for i in range(n) if s[i] == "0"]
    m = len(zeros)
    total = 0
    k = 0
    for i in range(n):
        while k < m and zeros[k] < i:
            k += 1
        z = 0
        while z * z + z <= n:
            lo = i if z == 0 else zeros[k + z - 1]
            hi = zeros[k + z] - 1 if k + z < m else n - 1
            need = i + z * z + z - 1
            if hi >= max(lo, need):
                total += hi - max(lo, need) + 1
            if k + z >= m:
                break
            z += 1
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def digits(count, zero_in, seed):
    return "".join("0" if next_random(seed) % zero_in == 0 else "1" for _ in range(count))


def main():
    cases = ["00011", "101101", "0", "1", "10", "1111011110"]
    print("[" + ", ".join(str(number_of_substrings(s)) for s in cases) + "]")
    seed = [3234]
    ones = "1" * 40000
    sparse = digits(40000, 50, seed)
    dense = digits(40000, 2, seed)
    print(f"[{number_of_substrings(ones)}, {number_of_substrings(sparse)}, {number_of_substrings(dense)}]")
    total = 0
    check = 0
    for _ in range(2000):
        count = 1 + next_random(seed) % 60
        zero_in = 1 + next_random(seed) % 8
        s = digits(count, zero_in, seed)
        found = number_of_substrings(s)
        total += found
        check = (check * 31 + found * count + zero_in) % 1000000007
    print(f"2000 random strings: substring sum {total}, checksum {check}")


main()
