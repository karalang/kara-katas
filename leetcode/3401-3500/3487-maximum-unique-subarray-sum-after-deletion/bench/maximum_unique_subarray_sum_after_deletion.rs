// LeetCode #3487 bench -- Rust: the star arm (one pass
// with a HashSet of the positive values already
// counted, tracking the largest element for the
// no-positive case) on 100 random instances of
// n = 20000 values in -5000..5000 from the LCG (seed
// 3487). The value range is widened past the
// constraints (-100..100) so the set holds thousands
// of distinct positives instead of saturating at 100.
// Generation is inside the timed region. The checksum
// folds in each answer (+ 100, as in the harness).

use std::collections::HashSet;

fn max_sum(nums: &[i64]) -> i64 {
    let mut seen: HashSet<i64> = HashSet::new();
    let mut total: i64 = 0;
    let mut best: i64 = nums[0];
    for &x in nums {
        if x > best {
            best = x;
        }
        if x > 0 && seen.insert(x) {
            total += x;
        }
    }
    if best <= 0 {
        best
    } else {
        total
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3487;
    let mut check: i64 = 0;
    for _case in 0..100 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..20000 {
            nums.push(next_random(&mut seed) % 10001 - 5000);
        }
        check = (check * 131 + max_sum(&nums) + 100) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
