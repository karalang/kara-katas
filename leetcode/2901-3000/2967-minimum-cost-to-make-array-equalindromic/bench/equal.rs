// LeetCode #2967: Minimum Cost to Make Array Equalindromic -- Rust
// mirror of equal.kara (★): the nearest palindromes at or below and at
// or above the median, found by stepping and reversing the digits.

fn reversed(x: i64) -> i64 {
    let (mut rest, mut back) = (x, 0);
    while rest > 0 {
        back = back * 10 + rest % 10;
        rest /= 10;
    }
    back
}

fn cost(nums: &[i64], y: i64) -> i64 {
    nums.iter().map(|x| (x - y).abs()).sum()
}

fn minimum_cost(nums: &[i64]) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let median = sorted[sorted.len() / 2];
    let mut low = median;
    while reversed(low) != low {
        low -= 1;
    }
    let mut high = median;
    while reversed(high) != high {
        high += 1;
    }
    cost(&sorted, low).min(cost(&sorted, high))
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (1000, 3i64);
    let mut seed = 2967i64;
    let cases: Vec<Vec<i64>> = (0..count)
        .map(|_| {
            (0..1000)
                .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000000)
                .collect()
        })
        .collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in cases.iter() {
            check = (check * 31 + minimum_cost(nums) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}");
}
