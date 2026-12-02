// LeetCode #2541 bench, Rust: the ★ arm (one pass over the differences)
// over 40 cases of 100000 values, 10 passes.

fn min_operations(nums1: &[i64], nums2: &[i64], k: i64) -> i64 {
    if k == 0 {
        return if nums1 == nums2 { 0 } else { -1 };
    }
    let (mut up, mut down) = (0, 0);
    for i in 0..nums1.len() {
        let d = nums1[i] - nums2[i];
        if d % k != 0 {
            return -1;
        }
        if d > 0 {
            down += d / k;
        } else {
            up += -d / k;
        }
    }
    if up == down { down } else { -1 }
}

fn main() {
    let mut seed: i64 = 2541;
    let mut next_random = || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let mut cases: Vec<(Vec<i64>, Vec<i64>, i64)> = Vec::new();
    for _ in 0..40 {
        let a = next_random();
        let k = (a * 32768 + next_random()) % 100000 + 1;
        let mut nums1 = Vec::new();
        let mut nums2 = Vec::new();
        let mut shift = 0;
        for i in 0..100000 {
            let x = next_random();
            let target = (x * 32768 + next_random()) % 400000000;
            shift = if i % 2 == 0 { next_random() % 7 - 3 } else { -shift };
            nums1.push(target + 3 * k + shift * k);
            nums2.push(target + 3 * k);
        }
        cases.push((nums1, nums2, k));
    }
    let mut check: i64 = 0;
    for pass in 0..10 {
        let start = (check % 40) as usize;
        for i in 0..40 {
            let (nums1, nums2, k) = &cases[(start + i) % 40];
            check = (check * 131 + min_operations(nums1, nums2, *k) + pass) % 1000000007;
        }
    }
    println!("10 passes over 40 cases of 100000 values: checksum {}", check);
}
