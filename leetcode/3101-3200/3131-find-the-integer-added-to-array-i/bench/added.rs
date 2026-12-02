// LeetCode #3131 -- the ★ arm in Rust: x is the smallest of nums2 less
// the smallest of nums1.

fn added_integer(nums1: &[i64], nums2: &[i64]) -> i64 {
    nums2.iter().min().unwrap() - nums1.iter().min().unwrap()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (4usize, 1000000usize);
    let mut seed = 3131i64;
    let mut pairs: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let nums1: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 1001).collect();
        let x = next_random(&mut seed) % 1001 - 500;
        let nums2: Vec<i64> = (0..n).map(|i| nums1[n - 1 - i] + x).collect();
        pairs.push((nums1, nums2));
    }
    let mut check: i64 = 0;
    for _ in 0..25 {
        for (nums1, nums2) in pairs.iter() {
            check = ((check * 31 + added_integer(nums1, nums2)) % 1000000007 + 1000000007) % 1000000007;
        }
    }
    println!("{count} pairs of {n} values, 25 rounds: checksum {check}");
}
