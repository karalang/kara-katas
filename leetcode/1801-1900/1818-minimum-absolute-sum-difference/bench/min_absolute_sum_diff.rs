// LeetCode #1818: Minimum Absolute Sum Difference -- the bench in Rust:
// the ★ arm over 100 calls on runs of 50000 to 99999 positions cut from
// two lists of 10^5 values from 1 to 10^5, built once, each run's length
// drawn from the checksum so far.

fn min_absolute_sum_diff(nums1: Vec<i64>, nums2: Vec<i64>) -> i64 {
    let mut sorted = nums1.clone();
    sorted.sort();
    let mut total = 0;
    let mut gain = 0;
    for i in 0..nums1.len() {
        let diff = (nums1[i] - nums2[i]).abs();
        total += diff;
        let at = sorted.partition_point(|&x| x < nums2[i]);
        if at < sorted.len() {
            gain = gain.max(diff - (sorted[at] - nums2[i]));
        }
        if at > 0 {
            gain = gain.max(diff - (nums2[i] - sorted[at - 1]));
        }
    }
    (total - gain) % 1000000007
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1818;
    let mut a: Vec<i64> = Vec::new();
    let mut b: Vec<i64> = Vec::new();
    for _ in 0..100000 {
        let hi = next_random(&mut seed);
        a.push(1 + (hi * 32768 + next_random(&mut seed)) % 100000);
        let hi = next_random(&mut seed);
        b.push(1 + (hi * 32768 + next_random(&mut seed)) % 100000);
    }
    let mut check: i64 = 0;
    for call in 0..100 {
        let n = (50000 + (check + call) % 50000) as usize;
        let got = min_absolute_sum_diff(a[..n].to_vec(), b[..n].to_vec());
        check = (check * 31 + got) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
