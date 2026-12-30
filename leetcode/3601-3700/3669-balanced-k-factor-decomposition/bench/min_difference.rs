// Bench for LeetCode #3669: the star arm on
// 5000 cases generated in the loop. The LCG
// seeded 3669 -- state = (state * 1103515245
// + 12345) % 2147483648 -- continues across
// cases, and each case is n = 60000 + state
// % 40001 (so n spans 60000..100000, the top
// of the constraint range) with k = 5, after
// one LCG step. Each case is split into 5
// positive factors minimizing max - min by
// the star arm's non-decreasing divisor
// search, and every output element x folds
// into the sink as check = (check * 131 + x)
// % 1000000007. Generation is inside the
// timed region for every implementation.
// Prints "5000 cases: checksum N".
//

fn pow_le(d: i64, slots: i64, rem: i64)
        -> bool {
    let mut acc: i64 = 1;
    for _i in 0..slots {
        if acc > rem / d {
            return false;
        }
        acc *= d;
    }
    acc <= rem
}

fn search(rem: i64, slots: i64, start: i64,
        cur: &mut Vec<i64>,
        best: &mut Vec<i64>,
        best_range: &mut i64) {
    if slots == 1 {
        if rem >= start {
            cur.push(rem);
            let r = cur[cur.len() - 1]
                - cur[0];
            if r < *best_range {
                *best_range = r;
                *best = cur.clone();
            }
            cur.pop();
        }
        return;
    }
    let mut d = start;
    while pow_le(d, slots, rem) {
        if rem % d == 0 {
            cur.push(d);
            search(rem / d, slots - 1, d,
                cur, best, best_range);
            cur.pop();
        }
        d += 1;
    }
}

fn min_difference(n: i64, k: i64)
        -> Vec<i64> {
    if n <= 0 || k <= 0 {
        return Vec::new();
    }
    if k == 1 {
        return vec![n];
    }
    let mut cur: Vec<i64> = Vec::new();
    let mut best: Vec<i64> = Vec::new();
    let mut best_range = n;
    search(n, k, 1, &mut cur, &mut best,
        &mut best_range);
    best
}

fn main() {
    let mut state: i64 = 3669;
    let mut check: i64 = 0;
    for _case in 0..5000 {
        state = (state * 1103515245
            + 12345) % 2147483648;
        let n = 60000 + state % 40001;
        let out = min_difference(n, 5);
        for x in out.iter() {
            check = (check * 131 + *x)
                % 1000000007;
        }
    }
    println!("5000 cases: checksum {}",
        check);
}
