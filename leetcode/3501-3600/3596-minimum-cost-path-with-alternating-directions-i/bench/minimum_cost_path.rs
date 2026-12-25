// Bench for LeetCode #3596: the star arm on
// 2000000 cases generated in the loop. Each
// case draws m and n uniform in 1..1000000
// (the constraint ceiling) from the LCG
// seeded 3596 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state /
// 65536 -- and every 1000th case is then
// overwritten with a reachable size, cycling
// (1, 1), (2, 1), (1, 2) by c % 1000, so the
// reachable answers recur among the
// unreachable ceiling-sized ones. Generation
// is inside the timed region for every
// implementation; the arm itself is O(1), so
// the loop and the LCG dominate. The sink
// folds every answer as check = (check * 131
// + ans + 2) % 1000000007 and prints
// "2000000 cases: checksum N".

fn min_cost(m: i64, n: i64) -> i64 {
    if m < 1 || n < 1 {
        return -1;
    }
    let s = m + n - 2;
    if s == 0 {
        return 1;
    }
    if s == 1 {
        return 1 + m * n;
    }
    -1
}

fn main() {
    let mut state: i64 = 3596;
    let mut check: i64 = 0;
    for c in 0..2000000i64 {
        state = (state * 1103515245 + 12345)
            % 2147483648;
        let mut m = 1 + (state / 65536)
            % 1000000;
        state = (state * 1103515245 + 12345)
            % 2147483648;
        let mut n = 1 + (state / 65536)
            % 1000000;
        if c % 1000 == 0 {
            m = 1;
            n = 1;
        } else if c % 1000 == 1 {
            m = 2;
            n = 1;
        } else if c % 1000 == 2 {
            m = 1;
            n = 2;
        }
        let ans = min_cost(m, n);
        check = (check * 131 + ans + 2)
            % 1000000007;
    }
    println!("2000000 cases: checksum {}", check);
}
