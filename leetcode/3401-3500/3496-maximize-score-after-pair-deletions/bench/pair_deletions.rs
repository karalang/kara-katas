// LeetCode #3496 bench -- Rust: the star arm
// (reverse thinking: total minus the minimum
// adjacent-pair sum, pair sums materialized) on 50
// random instances of n = 100000, values in
// -10000..=10000, from the LCG (seed 3496). n is
// even, so an adjacent pair survives; the total is
// a random walk of standard deviation ~1.8M
// against a minimum pair near -19000, so answers
// are large and sign-varying and the sink
// discriminates. Generation is inside the timed
// region. The checksum folds in each answer,
// residues folded back into range because answers
// can be negative.

fn max_score(nums: &[i64]) -> i64 {
    let total: i64 = nums.iter().sum();
    if nums.len() % 2 == 1 {
        return total - nums.iter().min().unwrap();
    }
    let pairs: Vec<i64> = nums.windows(2).map(|w| w[0] + w[1]).collect();
    total - pairs.iter().min().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3496;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            nums.push(next_random(&mut seed) * 20001 / 32768 - 10000);
        }
        check = ((check * 131 + max_score(&nums)) % 1000000007
            + 1000000007)
            % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
