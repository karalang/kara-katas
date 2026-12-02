// LeetCode #3162 -- the ★ arm in Rust: every pair tried, good when
// nums1[i] is a multiple of nums2[j] k.

fn number_of_pairs(nums1: &[i64], nums2: &[i64], k: i64) -> i64 {
    let mut good = 0;
    for &a in nums1.iter() {
        for &b in nums2.iter() {
            if a % (b * k) == 0 {
                good += 1;
            }
        }
    }
    good
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3162i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>, i64)> = Vec::new();
    for _ in 0..40000 {
        let nums1: Vec<i64> = (0..50).map(|_| 1 + next_random(&mut seed) % 50).collect();
        let nums2: Vec<i64> = (0..50).map(|_| 1 + next_random(&mut seed) % 50).collect();
        let k = 1 + next_random(&mut seed) % 4;
        cases.push((nums1, nums2, k));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (nums1, nums2, k) in cases.iter() {
        let pairs = number_of_pairs(nums1, nums2, *k);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    println!("40000 cases of 50 and 50 values: {} good pairs, checksum {}", total, check);
}
