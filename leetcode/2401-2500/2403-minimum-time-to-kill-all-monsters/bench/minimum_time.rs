// LeetCode #2403 bench -- Rust: the star arm (bottom-up DP over
// the killed set, gain = 1 + popcount(mask)) on 200 random cases from the LCG, 12 monsters each, powers 1..1000000.

fn minimum_time(power: &[i64]) -> i64 {
    let n = power.len();
    let mut dp: Vec<i64> = vec![i64::MAX; 1 << n];
    dp[0] = 0;
    for mask in 0..dp.len() {
        let gain = mask.count_ones() as i64 + 1;
        for i in 0..n {
            if mask & (1 << i) == 0 {
                let wait = (power[i] + gain - 1) / gain;
                let next = mask | (1 << i);
                dp[next] = dp[next].min(dp[mask] + wait);
            }
        }
    }
    dp[dp.len() - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2403;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut power: Vec<i64> = Vec::new();
        for _ in 0..12 {
            power.push(1 + next_random(&mut seed) % 1000000);
        }
        let got = minimum_time(&power);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
