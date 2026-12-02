// LeetCode #2969: Minimum Number of Coins for Fruits II -- Rust mirror
// of coins.kara (★): best[i] from the right as fruit i's price plus the
// cheapest next purchase in i + 1 ..= 2i + 2, the window's minimum kept
// in a `VecDeque`.
use std::collections::VecDeque;

fn minimum_coins(prices: &[i64]) -> i64 {
    let n = prices.len();
    let mut best = vec![0i64; n + 1];
    let mut window: VecDeque<usize> = VecDeque::new();
    window.push_back(n);
    for i in (0..n).rev() {
        let reach = (2 * i + 2).min(n);
        while window.back().is_some_and(|&j| j > reach) {
            window.pop_back();
        }
        best[i] = prices[i] + best[window.back().copied().unwrap_or(n)];
        while window.front().is_some_and(|&j| best[j] >= best[i]) {
            window.pop_front();
        }
        window.push_front(i);
    }
    best[0]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (200, 5i64);
    let mut seed = 2969i64;
    let cases: Vec<Vec<i64>> = (0..count)
        .map(|_| {
            (0..10000)
                .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 100000)
                .collect()
        })
        .collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for prices in cases.iter() {
            check = (check * 31 + minimum_coins(prices) + round) % 1000000007;
        }
    }
    println!("{count} lists of 10000 prices, {rounds} rounds: checksum {check}");
}
