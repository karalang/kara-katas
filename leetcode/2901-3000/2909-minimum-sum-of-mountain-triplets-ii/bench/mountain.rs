// LeetCode #2909: Minimum Sum of Mountain Triplets II -- the bench's Rust
// mirror (see mountain.kara).

fn minimum_sum(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut after = vec![i64::MAX; n];
    for k in (0..n - 1).rev() {
        after[k] = after[k + 1].min(nums[k + 1]);
    }
    let mut before = nums[0];
    let mut best = i64::MAX;
    for j in 1..n - 1 {
        if before < nums[j] && after[j] < nums[j] {
            best = best.min(before + nums[j] + after[j]);
        }
        before = before.min(nums[j]);
    }
    if best == i64::MAX { -1 } else { best }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (100, 5i64, 100000);
    let mut seed = 2909i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let a = next_random(&mut seed);
        let top = 1 + (a * 32768 + next_random(&mut seed)) % 100000000;
        let nums: Vec<i64> = (0..n)
            .map(|_| {
                let b = next_random(&mut seed);
                1 + (b * 32768 + next_random(&mut seed)) % top
            })
            .collect();
        cases.push(nums);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in cases.iter() {
            let best = minimum_sum(nums);
            total += best;
            check = (check * 31 + best + 1 + round) % 1000000007;
        }
    }
    println!("{count} cases of {n}, {rounds} rounds: sums total {total}, checksum {check}");
}
