// LeetCode #3132 -- the ★ arm in Rust: both sorted, the candidates
// b[0] - a[i] tried from i = 2 down, each checked in one two-pointer walk.

fn fits(a: &[i64], b: &[i64], x: i64) -> bool {
    let mut j = 0;
    let mut skipped = 0;
    for &v in a {
        if j < b.len() && v + x == b[j] {
            j += 1;
        } else {
            skipped += 1;
            if skipped > 2 {
                return false;
            }
        }
    }
    j == b.len()
}

fn minimum_added_integer(nums1: &[i64], nums2: &[i64]) -> i64 {
    let mut a = nums1.to_vec();
    let mut b = nums2.to_vec();
    a.sort();
    b.sort();
    for i in (0..3).rev() {
        let x = b[0] - a[i];
        if fits(&a, &b, x) {
            return x;
        }
    }
    panic!("no x fits")
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (3usize, 1000000i64);
    let mut seed = 3132i64;
    let mut pairs: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..count {
        let nums1: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 1001).collect();
        let first = next_random(&mut seed) % n;
        let second = (first + 1 + next_random(&mut seed) % (n - 1)) % n;
        let x = next_random(&mut seed) % 1001 - 500;
        let nums2: Vec<i64> = (0..n).rev().filter(|&i| i != first && i != second).map(|i| nums1[i as usize] + x).collect();
        pairs.push((nums1, nums2));
    }
    let mut check: i64 = 0;
    for _ in 0..2 {
        for (nums1, nums2) in pairs.iter() {
            check = ((check * 31 + minimum_added_integer(nums1, nums2)) % 1000000007 + 1000000007) % 1000000007;
        }
    }
    println!("{count} pairs of {n} values, 2 rounds: checksum {check}");
}
