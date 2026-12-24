// LeetCode #2431 bench -- Rust: the star arm (in-place
// budget-by-coupons knapsack) on 100 random cases from the
// LCG: 40 fruits each, price and tastiness 1..30, budget 150,
// 5 coupons.

fn max_tastiness(price: &[i64], tastiness: &[i64], max_amount: i64, max_coupons: i64) -> i64 {
    let width = (max_coupons + 1) as usize;
    let mut dp = vec![0i64; (max_amount as usize + 1) * width];
    for i in 0..price.len() {
        let p = price[i];
        let half = p / 2;
        let t = tastiness[i];
        for a in (half..max_amount + 1).rev() {
            for c in (0..max_coupons + 1).rev() {
                let at = a as usize * width + c as usize;
                let mut best = dp[at];
                if a >= p {
                    best = best.max(t + dp[(a - p) as usize * width + c as usize]);
                }
                if c > 0 {
                    best = best.max(t + dp[(a - half) as usize * width + (c - 1) as usize]);
                }
                dp[at] = best;
            }
        }
    }
    dp[max_amount as usize * width + max_coupons as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2431;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let mut price: Vec<i64> = Vec::new();
        let mut tastiness: Vec<i64> = Vec::new();
        for _ in 0..40 {
            price.push(1 + next_random(&mut seed) % 30);
            tastiness.push(1 + next_random(&mut seed) % 30);
        }
        let got = max_tastiness(&price, &tastiness, 150, 5);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
