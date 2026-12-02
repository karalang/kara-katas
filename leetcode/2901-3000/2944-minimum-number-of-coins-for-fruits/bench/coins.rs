// LeetCode #2944: Minimum Number of Coins for Fruits -- Rust mirror of
// coins.kara (★): from the back, each fruit's price plus the cheapest
// next purchase among `i + 1` to `2i + 1`.

fn minimum_coins(prices: &[i64]) -> i64 {
    let n = prices.len();
    let mut cost = vec![0i64; n + 2];
    for i in (1..n + 1).rev() {
        let mut next = cost[(2 * i + 1).min(n + 1)];
        for j in i + 1..(2 * i + 1).min(n + 1) {
            next = next.min(cost[j]);
        }
        cost[i] = prices[i - 1] + next;
    }
    cost[1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 1000;
    let rounds = 5;
    let mut seed = 2944;
    let cases: Vec<Vec<i64>> = (0..count).map(|_| (0..1000).map(|_| 1 + next_random(&mut seed) % 100000).collect()).collect();
    let mut check: i64 = 0;
    for round in 0..rounds {
        for prices in cases.iter() {
            check = (check * 31 + minimum_coins(prices) + round) % 1000000007;
        }
    }
    println!("{count} cases of 1000 fruits, {rounds} rounds: checksum {check}");
}
