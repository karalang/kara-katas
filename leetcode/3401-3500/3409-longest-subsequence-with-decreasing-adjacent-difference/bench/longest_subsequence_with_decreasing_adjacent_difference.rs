// LeetCode #3409 bench -- Rust: the star arm (DP by
// value and difference with a suffix maximum over the
// difference, dp[v][d] the longest valid subsequence
// ending at a seen v with last difference at least d,
// stored flat as dp[v * 300 + d]) on 8 queries from the
// LCG, each of length 10000 with values in 1..300, so
// every call sweeps 10000 * 300 difference states. The
// checksum folds in each answer.

fn longest_subsequence(nums: &[i64]) -> i64 {
    let mut dp = vec![0i64; 301 * 300];
    let mut ans = 0;
    for &x in nums {
        let mut suffix = 0;
        for d in (0..300i64).rev() {
            let mut best = 0;
            if x - d >= 1 {
                best = best.max(dp[((x - d) * 300 + d) as usize]);
            }
            if x + d <= 300 {
                best = best.max(dp[((x + d) * 300 + d) as usize]);
            }
            let cur = if best > 0 { best + 1 } else { 0 };
            suffix = suffix.max(cur);
            let val = suffix.max(1);
            let idx = (x * 300 + d) as usize;
            if val > dp[idx] {
                dp[idx] = val;
            }
        }
        ans = ans.max(suffix).max(1);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3409;
    let mut check: i64 = 0;
    for _ in 0..8 {
        let nums: Vec<i64> = (0..10000)
            .map(|_| 1 + next_random(&mut seed) % 300)
            .collect();
        check = (check * 131 + longest_subsequence(&nums)) % 1000000007;
    }
    println!("8 queries: checksum {}", check);
}
