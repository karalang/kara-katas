// Bench for LeetCode #3699: the star arm on
// 20 cases generated in the loop. The LCG
// seeded 3699 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case draws
// a length n uniform in 250..500, a width m
// uniform in 250..500 and l uniform in
// 1..1500 (so r = l + m - 1 stays within the
// 2000 ceiling), about 2.47 million DP cells
// in all. Each case runs the symmetry-folded
// suffix DP: one up array, a reverse suffix
// pass and a forward copy per round, the
// answer twice the final sum modulo 10^9 + 7;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "20 cases: checksum
// N".

fn zig_zag_arrays(n: i64, l: i64, r: i64) -> i64 {
    let m = r - l + 1;
    if n <= 0 || m <= 0 {
        return 0;
    }
    if n == 1 {
        return m % 1000000007;
    }
    let m = m as usize;
    let mut up: Vec<i64> = vec![1; m];
    let mut suf: Vec<i64> = vec![0; m + 1];
    for _round in 1..n {
        let mut run: i64 = 0;
        for i in (0..m).rev() {
            run = (run + up[i]) % 1000000007;
            suf[i] = run;
        }
        for j in 0..m {
            up[j] = suf[m - j];
        }
    }
    let mut total: i64 = 0;
    for i in 0..m {
        total = (total + up[i]) % 1000000007;
    }
    (2 * total) % 1000000007
}

fn fold(check: i64, val: i64) -> i64 {
    (check * 131 + val) % 1000000007
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3699;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let n = 250 + next_random(&mut state) % 251;
        let m = 250 + next_random(&mut state) % 251;
        let l = 1 + next_random(&mut state) % 1500;
        check = fold(check,
            zig_zag_arrays(n, l, l + m - 1));
    }
    println!("20 cases: checksum {}", check);
}
