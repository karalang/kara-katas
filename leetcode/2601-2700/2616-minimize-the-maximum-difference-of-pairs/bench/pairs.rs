// LeetCode #2616: Minimize the Maximum Difference of Pairs -- the ★ arm in
// Rust, benched: sorted, the limit binary-searched, the pairs within it
// counted greedily over neighbours, and the same workload as pairs.kara.

fn pairs_within(sorted: &[i64], limit: i64) -> i64 {
    let mut pairs = 0;
    let mut i = 1;
    while i < sorted.len() {
        if sorted[i] - sorted[i - 1] <= limit {
            pairs += 1;
            i += 2;
        } else {
            i += 1;
        }
    }
    pairs
}

fn minimize_max(nums: &[i64], p: i64) -> i64 {
    let mut sorted = nums.to_vec();
    sorted.sort();
    let mut lo = 0;
    let mut hi = sorted[sorted.len() - 1] - sorted[0];
    while lo < hi {
        let mid = (lo + hi) / 2;
        if pairs_within(&sorted, mid) >= p {
            hi = mid;
        } else {
            lo = mid + 1;
        }
    }
    lo
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let n = 20000i64;
    let mut seed = 2616i64;
    let mut nums: Vec<i64> = (0..n).map(|_| wide(&mut seed) % 1000000000).collect();
    let mut check = 0i64;
    for pass in 0..600i64 {
        for _ in 0..100 {
            let at = wide(&mut seed) % n;
            nums[at as usize] = wide(&mut seed) % 1000000000;
        }
        let p = wide(&mut seed) % (n / 2 + 1);
        check = (check * 31 + minimize_max(&nums, p) % 1000000007 + pass) % 1000000007;
    }
    println!("600 passes over 20000 numbers: checksum {}", check);
}
