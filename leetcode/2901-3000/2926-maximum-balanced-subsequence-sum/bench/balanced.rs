// LeetCode #2926: Maximum Balanced Subsequence Sum -- the bench's Rust
// mirror (see balanced.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn max_balanced_subsequence_sum(nums: &[i64]) -> i64 {
    let n = nums.len();
    let largest = *nums.iter().max().unwrap();
    if largest <= 0 {
        return largest;
    }
    let keys: Vec<i64> = (0..n).map(|i| nums[i] - i as i64).collect();
    let mut sorted = keys.clone();
    sorted.sort();
    sorted.dedup();
    let mut tree = vec![0i64; sorted.len() + 1];
    let mut best = 0;
    for i in 0..n {
        if nums[i] <= 0 {
            continue;
        }
        let rank = sorted.partition_point(|&y| y <= keys[i]);
        let mut before = 0;
        let mut r = rank;
        while r > 0 {
            before = before.max(tree[r]);
            r -= r & r.wrapping_neg();
        }
        let here = nums[i] + before;
        best = best.max(here);
        let mut w = rank;
        while w < tree.len() {
            tree[w] = tree[w].max(here);
            w += w & w.wrapping_neg();
        }
    }
    best
}

fn main() {
    let (count, rounds, n) = (30usize, 3i64, 100000i64);
    let tops = [1000i64, 1000000000];
    let mut seed = 2926i64;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for c in 0..count {
        let top = tops[c % 2];
        let slope = (c % 3) as i64;
        let nums: Vec<i64> = (0..n)
            .map(|i| {
                let hi = next_random(&mut seed);
                let x = (hi * 32768 + next_random(&mut seed)) % (2 * top + 1) - top;
                (x + slope * i).min(1000000000)
            })
            .collect();
        cases.push(nums);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in &cases {
            let best = max_balanced_subsequence_sum(nums);
            check = (check * 31 + best % 1000000007 + 1000000007 + round) % 1000000007;
        }
    }
    println!("{count} arrays of {n}, {rounds} rounds: checksum {check}");
}
