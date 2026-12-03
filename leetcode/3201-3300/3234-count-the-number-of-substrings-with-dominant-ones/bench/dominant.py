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
    # 3 strings of 40000 digits, the constraints' most, a 0 one time in
    # 2 to 50; all drawn before any is answered
    seed = [3234]
    strings = []
    for _ in range(3):
        zero_in = 2 + next_random(seed) % 49
        strings.append(digits(40000, zero_in, seed))
    total = 0
    check = 0
    for s in strings:
        count = number_of_substrings(s)
        total += count
        check = (check * 31 + count % 1000003) % 1000000007
    print(f"3 strings of 40000 digits: substring sum {total}, checksum {check}")


main()
