// LeetCode #3139 -- the ★ arm in Rust: every final value t from the
// maximum to twice it is priced, pairs as many as the widest share
// allows, when pairs pay off at all.

fn cost_at(t: i64, n: i64, low: i64, deficit: i64, cost1: i64, cost2: i64) -> i64 {
    let total = deficit + n * t;
    let widest = t - low;
    if 2 * widest > total {
        let pairs = total - widest;
        pairs * cost2 + (widest - pairs) * cost1
    } else {
        total / 2 * cost2 + total % 2 * cost1
    }
}

fn min_cost_to_equalize_array(nums: &[i64], cost1: i64, cost2: i64) -> i64 {
    let m = 1000000007;
    let n = nums.len() as i64;
    let high = *nums.iter().max().unwrap();
    let low = *nums.iter().min().unwrap();
    let deficit = -nums.iter().sum::<i64>();
    if n <= 2 || 2 * cost1 <= cost2 {
        return (deficit + n * high) % m * cost1 % m;
    }
    let mut best = i64::MAX;
    for t in high..=2 * high {
        best = best.min(cost_at(t, n, low, deficit, cost1, cost2));
    }
    best % m
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    1 + (a * 32768 + b) % top
}

fn main() {
    let spreads = [10i64, 100, 1000, 10000, 100000, 1000000];
    let mut seed = 3139i64;
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for &spread in spreads.iter() {
        let nums: Vec<i64> = (0..100000).map(|_| 1000000 - draw(spread, &mut seed) + 1).collect();
        let cost1 = draw(1000000, &mut seed);
        let cost2 = cost1 + draw(cost1, &mut seed) - 1;
        cases.push((nums, cost1, cost2));
    }
    let mut check = 0i64;
    for _ in 0..3 {
        for (nums, cost1, cost2) in cases.iter() {
            check = (check * 31 + min_cost_to_equalize_array(nums, *cost1, *cost2)) % 1000000007;
        }
    }
    println!("6 arrays of 100000 values, 3 rounds: checksum {check}");
}
