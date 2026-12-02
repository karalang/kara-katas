# LeetCode #3006: Find Beautiful Indices in the Given Array I -- mirrors
# beautiful.kara: every place where a starts and where b starts, then one
# pointer into b's places walked forward with the a places.


def starts(s, p):
    found = []
    if len(p) > len(s):
        return found
    for i in range(len(s) - len(p) + 1):
        if s[i:i + len(p)] == p:
            found.append(i)
    return found


def beautiful_indices(s, a, b, k):
    at_a = starts(s, a)
    at_b = starts(s, b)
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
    long = "ab" * 50000
    near = beautiful_indices(long, "ab", "ba", 1)
    never = beautiful_indices(long, "abab", "bb", 100000)
    print(f"{len(near)} {near[-1]} {len(never)}")
    seed = [3006]
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 200
        letters = 2 + next_random(seed) % 2
        s = some_string(n, letters, seed)
        a = some_string(1 + next_random(seed) % 3, letters, seed)
        b = some_string(1 + next_random(seed) % 3, letters, seed)
        k = 1 + next_random(seed) % n
        found = beautiful_indices(s, a, b, k)
        total += len(found)
        for i in found:
            check = (check * 31 + i + 1) % 1000000007
        check = (check * 31 + len(found)) % 1000000007
    print(f"2000 random strings: {total} indices, checksum {check}")


main()
