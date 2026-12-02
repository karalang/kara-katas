# LeetCode #1904: The Number of Full Rounds You Have Played --
# the ★ arm in Python


def minutes(t):
    h, m = t.split(":", 1)
    return int(h) * 60 + int(m)


def number_of_rounds(login_time, logout_time):
    start = minutes(login_time)
    end = minutes(logout_time)
    if end < start:
        end += 24 * 60
    return max(end // 15 - (start + 14) // 15, 0)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def clock(m):
    return f"{m // 60:02}:{m % 60:02}"


def rounds(login, logout):
    return number_of_rounds(clock(login), clock(logout))


def main():
    print(f"{number_of_rounds('09:31', '10:14')} {number_of_rounds('21:30', '03:00')}")
    pairs = [("00:00", "00:15"), ("00:01", "00:15"), ("00:00", "23:59"), ("23:59", "00:00"), ("00:15", "00:00"), ("12:00", "11:59"), ("00:14", "00:16"), ("23:45", "00:15")]
    print(" ".join(str(number_of_rounds(a, b)) for a, b in pairs))
    longest = 0
    shortest = 0
    for m in range(1440):
        longest += rounds(m, (m + 1439) % 1440)
        shortest += rounds(m, (m + 1) % 1440)
    print(f"the most: {longest} {shortest}")
    seed = [1904]
    none = 0
    check = 0
    for c in range(3000):
        login = next_random(seed) % 1440
        logout = (login + 1 + next_random(seed) % 60) % 1440 if c % 3 == 0 else next_random(seed) % 1440
        while logout == login:
            logout = next_random(seed) % 1440
        r = rounds(login, logout)
        if r == 0:
            none += 1
        check = (check * 31 + r) % 1000000007
    print(f"3000 random cases: {none} with no full round, checksum {check}")


main()
