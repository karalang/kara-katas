// LeetCode #3048 -- the bench twin of mark.kara in Rust.
fn can_mark_by(nums: &[i64], change_indices: &[i64], s: usize) -> bool {
    let n = nums.len();
    let mut last: Vec<i64> = vec![-1; n];
    for t in 0..s {
        last[(change_indices[t] - 1) as usize] = t as i64;
    }
    if last.iter().any(|&t| t < 0) {
        return false;
    }
    let mut free = 0;
    for t in 0..s {
        let i = (change_indices[t] - 1) as usize;
        if last[i] == t as i64 {
            if free < nums[i] {
                return false;
            }
            free -= nums[i];
        } else {
            free += 1;
        }
    }
    true
}

fn earliest_second_to_mark_indices(nums: &[i64], change_indices: &[i64]) -> i64 {
    let (mut lo, mut hi) = (1, change_indices.len() + 1);
    while lo < hi {
        let mid = (lo + hi) / 2;
        if can_mark_by(nums, change_indices, mid) {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    if lo > change_indices.len() { -1 } else { lo as i64 }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, m, rounds) = (1000, 200, 2000, 10);
    let mut seed = 3048;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 6).collect();
        let change_indices: Vec<i64> = (0..m).map(|_| 1 + next_random(&mut seed) % n).collect();
        cases.push((nums, change_indices));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (nums, change_indices) in cases.iter() {
            check = (check * 31 + earliest_second_to_mark_indices(nums, change_indices) + 1 + round) % 1000000007;
        }
    }
    println!("{} cases of {} indices and {} seconds, {} rounds: checksum {}", count, n, m, rounds, check);
}
