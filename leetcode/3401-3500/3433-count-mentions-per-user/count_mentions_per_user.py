#!/usr/bin/env python3
# LeetCode #3433: Count Mentions Per User -- Python
# mirror of the star arm: sort by (timestamp,
# OFFLINE before MESSAGE), a return-time array
# (online at t exactly when back[i] <= t), and a
# lazy ALL counter added to every answer at the
# end. HERE scans the return times; idN counts
# user N regardless of status, duplicates each
# time they appear.


def count_mentions_per_user(number_of_users, events):
    ev = sorted(
        events, key=lambda e: (int(e[1]), 0 if e[0] == "OFFLINE" else 1)
    )
    ans = [0] * number_of_users
    back = [0] * number_of_users
    all_lazy = 0
    for kind, ts, payload in ev:
        t = int(ts)
        if kind == "OFFLINE":
            back[int(payload)] = t + 60
        else:
            for tok in payload.split(" "):
                if tok == "ALL":
                    all_lazy += 1
                elif tok == "HERE":
                    for i in range(number_of_users):
                        if back[i] <= t:
                            ans[i] += 1
                else:
                    ans[int(tok[2:])] += 1
    return [x + all_lazy for x in ans]


def fold_check(check, ans):
    for x in ans:
        check = (check * 131 + x + 1) % 1000000007
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def gen_case(seed, users, n_events):
    # Eight draws per event, always, so the stream
    # matches the Kara harness exactly; OFFLINE only
    # for a candidate online at that time.
    ev = []
    back = [0] * users
    t = 0
    for _i in range(n_events):
        seed, r = next_random(seed)
        t += r % 30
        seed, r = next_random(seed)
        kind = r % 4
        seed, r = next_random(seed)
        cand = r % users
        seed, r = next_random(seed)
        mtype = r % 3
        seed, r = next_random(seed)
        k = 1 + r % 3
        toks_all = []
        for _j in range(3):
            seed, r = next_random(seed)
            toks_all.append(r % users)
        if kind == 0 and back[cand] <= t:
            ev.append(["OFFLINE", str(t), str(cand)])
            back[cand] = t + 60
        else:
            if mtype == 0:
                mentions = "ALL"
            elif mtype == 1:
                mentions = "HERE"
            else:
                mentions = " ".join(f"id{toks_all[j]}" for j in range(k))
            ev.append(["MESSAGE", str(t), mentions])
    return seed, ev


def show(ans):
    return ",".join(str(x) for x in ans)


def main():
    shown = [
        show(count_mentions_per_user(2, [["MESSAGE", "10", "id1 id0"], ["OFFLINE", "11", "0"], ["MESSAGE", "71", "HERE"]])),
        show(count_mentions_per_user(2, [["MESSAGE", "10", "id1 id0"], ["OFFLINE", "11", "0"], ["MESSAGE", "12", "ALL"]])),
        show(count_mentions_per_user(2, [["OFFLINE", "10", "0"], ["MESSAGE", "12", "HERE"]])),
        show(count_mentions_per_user(1, [])),
        show(count_mentions_per_user(3, [["MESSAGE", "0", "ALL"]])),
        show(count_mentions_per_user(3, [["MESSAGE", "0", "HERE"]])),
        show(count_mentions_per_user(2, [["OFFLINE", "10", "0"], ["MESSAGE", "70", "HERE"]])),
        show(count_mentions_per_user(2, [["OFFLINE", "10", "0"], ["MESSAGE", "69", "HERE"]])),
        show(count_mentions_per_user(2, [["MESSAGE", "10", "HERE"], ["OFFLINE", "10", "0"]])),
        show(count_mentions_per_user(2, [["MESSAGE", "5", "id0 id0 id1 id0"]])),
        show(count_mentions_per_user(2, [["OFFLINE", "0", "1"], ["MESSAGE", "10", "ALL HERE id1"]])),
        show(count_mentions_per_user(2, [["MESSAGE", "71", "HERE"], ["OFFLINE", "11", "0"], ["MESSAGE", "10", "id1 id0"]])),
        show(count_mentions_per_user(12, [["MESSAGE", "0", "id11 id11"]])),
        show(count_mentions_per_user(2, [["OFFLINE", "0", "0"], ["MESSAGE", "59", "HERE"], ["MESSAGE", "60", "HERE"], ["OFFLINE", "61", "0"], ["MESSAGE", "121", "HERE"]])),
        show(count_mentions_per_user(2, [["OFFLINE", "5", "0"], ["MESSAGE", "6", "ALL"], ["MESSAGE", "65", "HERE"]])),
        show(count_mentions_per_user(3, [["OFFLINE", "10", "0"], ["OFFLINE", "10", "2"], ["MESSAGE", "10", "HERE"], ["MESSAGE", "70", "HERE"]])),
    ]
    print(" ".join(shown))
    # the big case: 100 users, 50 rounds; per round
    # an even user gains 2, an odd user 3, user 99
    # gains 5 (see the Kara harness).
    big = []
    for r in range(50):
        t = r * 100
        for u in range(100):
            if u % 2 == 0:
                big.append(["OFFLINE", str(t), str(u)])
        big.append(["MESSAGE", str(t + 10), "HERE"])
        big.append(["MESSAGE", str(t + 10), "ALL"])
        big.append(["MESSAGE", str(t + 60), "HERE"])
        big.append(["MESSAGE", str(t + 61), "id99 id99"])
    big_ans = count_mentions_per_user(100, big)
    print(f"big case: {sum(big_ans)} {big_ans[0]} {big_ans[1]} {big_ans[99]}")
    seed = 3433
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        users = 1 + r % 8
        seed, r = next_random(seed)
        n_events = r % 21
        seed, ev = gen_case(seed, users, n_events)
        check = fold_check(check, count_mentions_per_user(users, ev))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
