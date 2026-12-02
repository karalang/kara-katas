// LeetCode #2941 bench -- mirror of gcd.kara: for each end, the runs of
// starts sharing a gcd, each with its earliest start.
fn gcd(a: i64, b: i64) -> i64 {
    if b == 0 { a } else { gcd(b, a % b) }
}

fn max_gcd_sum(nums: &[i64], k: i64) -> i64 {
    let n = nums.len();
    let mut before: Vec<i64> = vec![0; n + 1];
    for i in 0..n {
        before[i + 1] = before[i] + nums[i];
    }
    let mut best = 0;
    let mut runs: Vec<(i64, i64)> = Vec::new();
    for r in 0..n {
        let mut next: Vec<(i64, i64)> = Vec::new();
        for &(g, start) in runs.iter() {
            let h = gcd(g, nums[r]);
            if !next.is_empty() && next[next.len() - 1].0 == h {
                continue;
            }
            next.push((h, start));
        }
        if next.is_empty() || next[next.len() - 1].0 != nums[r] {
            next.push((nums[r], r as i64));
        }
        runs = next;
        for &(g, start) in runs.iter() {
            if r as i64 - start + 1 >= k {
                best = best.max((before[r + 1] - before[start as usize]) * g);
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 20;
    let rounds = 4;
    let mut seed = 2941;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for c in 0..count {
        let base = [1, 2, 6, 12][c % 4];
        let nums: Vec<i64> = (0..100000).map(|_| base * (1 + next_random(&mut seed) % 30000)).collect();
        let k = 1 + next_random(&mut seed) % 1000;
        cases.push((nums, k));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (nums, k) in cases.iter() {
            check = (check * 31 + max_gcd_sum(nums, *k) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} arrays of 100000, {} rounds: checksum {}", count, rounds, check);
}
