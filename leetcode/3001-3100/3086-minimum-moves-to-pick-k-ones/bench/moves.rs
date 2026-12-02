// LeetCode #3086 bench -- the ★ arm's mirror: the run of up to 3 and the
// made ones, or every change used and the best window by prefix sums.

fn minimum_moves(nums: &[i64], k: i64, max_changes: i64) -> i64 {
    let mut run = 0i64;
    let mut longest = 0i64;
    let mut ones: Vec<i64> = Vec::new();
    for (i, &x) in nums.iter().enumerate() {
        if x == 1 {
            run += 1;
            ones.push(i as i64);
        } else {
            run = 0;
        }
        longest = longest.max(run);
    }
    let near = longest.min(3).min(k);
    if near + max_changes >= k {
        return (near - 1).max(0) + 2 * (k - near);
    }
    let need = (k - max_changes) as usize;
    let mut prefix = vec![0i64; ones.len() + 1];
    for i in 0..ones.len() {
        prefix[i + 1] = prefix[i] + ones[i];
    }
    let mut best = i64::MAX;
    for l in 0..ones.len() - need + 1 {
        let r = l + need;
        let m = l + need / 2;
        let left = ones[m] * (m - l) as i64 - (prefix[m] - prefix[l]);
        let right = (prefix[r] - prefix[m + 1]) - ones[m] * (r - m - 1) as i64;
        best = best.min(left + right);
    }
    best + 2 * max_changes
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (8usize, 400000usize, 3usize);
    let mut seed: i64 = 3086;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..size).map(|_| if next_random(&mut seed) % 2 == 0 { 1 } else { 0 }).collect();
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (i, nums) in cases.iter().enumerate() {
            let k = (1000 * (round + 1) + 37 * i) as i64;
            let changes = (10 * i + round) as i64;
            check = (check * 31 + minimum_moves(nums, k, changes) % 1000000007) % 1000000007;
        }
    }
    println!("{} arrays of {} places, {} rounds: checksum {}", count, size, rounds, check);
}
