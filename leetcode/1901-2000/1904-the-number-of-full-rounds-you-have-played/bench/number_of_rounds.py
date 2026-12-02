# LeetCode #1904: The Number of Full Rounds You Have Played --
# the bench in Python: the ★ arm over 20000000 calls, as number_of_rounds.kara


def minutes(t):
    h, m = t.split(":", 1)
    return int(h) * 60 + int(m)


def number_of_rounds(login_time, logout_time):
    start = minutes(login_time)
    end = minutes(logout_time)
    if end < start:
        end += 24 * 60
    return max(end // 15 - (start + 14) // 15, 0)


def main():
    times = [f"{m // 60:02}:{m % 60:02}" for m in range(1440)]
    check = 0
    for i in range(20000000):
        a = (check + i) % 1440
        b = (a + 1 + (check // 7 + i * 13) % 1439) % 1440
        check = (check * 31 + number_of_rounds(times[a], times[b])) % 1000000007
    print(f"20000000 calls: checksum {check}")


main()
