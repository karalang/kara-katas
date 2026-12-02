// LeetCode #2934: Minimum Operations to Maximize Last Elements in Arrays
// -- the bench's Rust mirror (see ops.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn swaps_under(nums1: &[i64], nums2: &[i64], a: i64, b: i64) -> Option<i64> {
    let mut swaps = 0;
    for i in 0..nums1.len() - 1 {
        if nums1[i] <= a && nums2[i] <= b {
            continue;
        }
        if nums2[i] <= a && nums1[i] <= b {
            swaps += 1;
        } else {
            return None;
        }
    }
    Some(swaps)
}

fn min_operations(nums1: &[i64], nums2: &[i64]) -> i64 {
    let n = nums1.len();
    let kept = swaps_under(nums1, nums2, nums1[n - 1], nums2[n - 1]);
    let swapped = swaps_under(nums1, nums2, nums2[n - 1], nums1[n - 1]).map(|s| s + 1);
    match (kept, swapped) {
        (Some(k), Some(s)) => k.min(s),
        (Some(k), None) => k,
        (None, Some(s)) => s,
        (None, None) => -1,
    }
}

fn main() {
    let (count, rounds) = (4000usize, 8i64);
    let mut seed = 2934i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let draw = |seed: &mut i64| -> Vec<i64> {
            (0..1000)
                .map(|_| {
                    let hi = next_random(seed);
                    1 + (hi * 32768 + next_random(seed)) % 999999000
                })
                .collect()
        };
        let mut nums1 = draw(&mut seed);
        let mut nums2 = draw(&mut seed);
        nums1[999] = 999999000 + next_random(&mut seed) % 1000;
        nums2[999] = 999999000 + next_random(&mut seed) % 1000;
        cases.push((nums1, nums2));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (nums1, nums2) in &cases {
            check = (check * 31 + min_operations(nums1, nums2) + 1 + round) % 1000000007;
        }
    }
    println!("{count} pairs of 1000, {rounds} rounds: checksum {check}");
}
