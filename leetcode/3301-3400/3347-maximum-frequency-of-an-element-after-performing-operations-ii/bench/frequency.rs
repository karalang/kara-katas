// LeetCode #3347 -- the bench in Rust, the ★ arm: sorted, and for each
// distinct value `v` the targets `v - k`, `v` and `v + k` tried,
// `partition_point` counting the values in `[x - k, x + k]` and those
// equal to `x`.

fn max_frequency(nums: &Vec<i64>, k: i64, num_operations: i64) -> i64 {
    let mut sorted = nums.clone();
    sorted.sort();
    let n = sorted.len();
    let mut best = 0;
    for i in 0..n {
        if i > 0 && sorted[i] == sorted[i - 1] {
            continue;
        }
        let v = sorted[i];
        for x in [v - k, v, v + k] {
            let from = sorted.partition_point(|&y| y < x - k) as i64;
            let to = sorted.partition_point(|&y| y <= x + k) as i64;
            let equal = (sorted.partition_point(|&y| y <= x) - sorted.partition_point(|&y| y < x)) as i64;
            best = best.max((to - from).min(equal + num_operations));
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 20 arrays of 100000 values, the constraints' most, all drawn before
    // any is answered: values up to a top of 10^3 to 10^9, k up to 10^6,
    // and up to 100000 operations
    let mut seed: i64 = 3347;
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for _ in 0..20 {
        let top = 10i64.pow((3 + next_random(&mut seed) % 7) as u32);
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..100000 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            nums.push(1 + (a * 32768 + b) % top);
        }
        let k = next_random(&mut seed) * 32 % 1000001;
        let ops = next_random(&mut seed) * 4 % 100001;
        cases.push((nums, k, ops));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (nums, k, ops) in &cases {
        let best = max_frequency(nums, *k, *ops);
        total += best;
        check = (check * 31 + best) % 1000000007;
    }
    println!("{} arrays of 100000 values: sum {}, checksum {}", cases.len(), total, check);
}
