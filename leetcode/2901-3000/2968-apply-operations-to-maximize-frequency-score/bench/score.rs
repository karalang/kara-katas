// LeetCode #2968: Apply Operations to Maximize Frequency Score -- Rust
// mirror of score.kara (★): the numbers sorted, and two pointers over
// them, the left moving in while moving the run to its median costs more
// than k, each cost read from prefix sums.

fn max_frequency_score(nums: &[i64], k: i64) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut prefix = vec![0i64];
    for &x in &sorted {
        prefix.push(prefix[prefix.len() - 1] + x);
    }
    let cost = |l: usize, r: usize| {
        let m = (l + r) / 2;
        sorted[m] * (m - l) as i64 - (prefix[m] - prefix[l]) + (prefix[r + 1] - prefix[m + 1])
            - sorted[m] * (r - m) as i64
    };
    let (mut best, mut left) = (0usize, 0usize);
    for right in 0..sorted.len() {
        while cost(left, right) > k {
            left += 1;
        }
        best = best.max(right - left + 1);
    }
    best as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (2000, 5i64);
    let mut seed = 2968i64;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..1000)
            .map(|_| 1 + (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 1000000)
            .collect();
        let k = (next_random(&mut seed) * 32768 + next_random(&mut seed)) % 100000000;
        cases.push((nums, k));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums, k) in cases.iter() {
            check = (check * 31 + max_frequency_score(nums, *k) + round) % 1000000007;
        }
    }
    println!("{count} arrays of 1000 numbers, {rounds} rounds: checksum {check}");
}
