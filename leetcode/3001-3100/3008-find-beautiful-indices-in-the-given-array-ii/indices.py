# LeetCode #3008: Find Beautiful Indices in the Given Array II -- mirrors
# indices.kara: the places where a and b start by Knuth-Morris-Pratt,
# then one pointer into b's places walked forward with the a places.


def kmp_starts(s, p):
    m = len(p)
    fail = [0] * m
    q = 0
    for i in range(1, m):
        while q > 0 and p[i] != p[q]:
            q = fail[q - 1]
        if p[i] == p[q]:
            q += 1
        fail[i] = q
    found = []
    q = 0
    for i in range(len(s)):
        while q > 0 and s[i] != p[q]:
            q = fail[q - 1]
        if s[i] == p[q]:
            q += 1
        if q == m:
            found.append(i + 1 - m)
            q = fail[q - 1]
    return found


def beautiful_indices(s, a, b, k):
    at_a = kmp_starts(s, a)
    at_b = kmp_starts(s, b)
    answer = []
    j = 0
    for i in at_a:
        while j < len(at_b) and at_b[j] < i - k:
            j += 1
        if j < len(at_b) and at_b[j] <= i + k:
            answer.append(i)
    return answer


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def some_string(n, letters, seed):
    return "".join(chr(ord("a") + next_random(seed) % letters) for _ in range(n))


def main():
    first = beautiful_indices("isawsquirrelnearmysquirrelhouseohmy", "my", "squirrel", 15)
    second = beautiful_indices("abcd", "a", "a", 4)
    print(f"{first} {second}")
    n = 500000
    seed = [3008]
    zigzag = "ab" * (n // 2)
    near = beautiful_indices(zigzag, "ab", "ba", 1)
    lone = "a" * 250000 + "b" + "a" * 249999
    before = "a" * 1000 + "b"
    after = "b" + "a" * 1000
    wide = beautiful_indices(lone, before, after, 1000)
    narrow = beautiful_indices(lone, before, after, 999)
    random = some_string(n, 3, seed)
    head = random[0:300000]
    tail = random[200000:n]
    reach = beautiful_indices(random, head, tail, 200000)
    short = beautiful_indices(random, head, tail, 199999)
    print(f"{len(near)} {near[-1]} {wide} {narrow} {reach} {short}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 200
        letters = 2 + next_random(seed) % 2
        s = some_string(n, letters, seed)
        a = some_string(1 + next_random(seed) % 6, letters, seed)
        b = some_string(1 + next_random(seed) % 6, letters, seed)
        k = 1 + next_random(seed) % n
        found = beautiful_indices(s, a, b, k)
        total += len(found)
        for i in found:
            check = (check * 31 + i + 1) % 1000000007
        check = (check * 31 + len(found)) % 1000000007
    print(f"2000 random strings: {total} indices, checksum {check}")


main()
