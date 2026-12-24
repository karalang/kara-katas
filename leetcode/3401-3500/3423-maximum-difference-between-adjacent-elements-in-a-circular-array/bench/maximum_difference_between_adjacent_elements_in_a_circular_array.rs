// LeetCode #3423 bench -- Rust: the star arm
// (windows iterator plus the wrap pair) on 100
// arrays from the LCG, each 100000 values in
// -1000..1000, far beyond the constraint box
// (n <= 100, values +-100) so the scan is measurable.
// The checksum folds in each answer. Generation is
// inside the timed region.

fn max_adjacent_distance(nums: &[i64]) -> i64 {
    let n = nums.len();
    if n < 2 {
        return 0;
    }
    let inner = nums
        .windows(2)
        .map(|w| (w[1] - w[0]).abs())
        .max()
        .unwrap_or(0);
    inner.max((nums[0] - nums[n - 1]).abs())
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3423;
    let mut check: i64 = 0;
    for _q in 0..100 {
        let mut nums: Vec<i64> = Vec::new();
        for _v in 0..100000 {
            nums.push(next_random(&mut seed) % 2001 - 1000);
        }
        let got = max_adjacent_distance(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 queries: checksum {}", check);
}
