// LeetCode #1885: Count Pairs in Two Arrays -- the bench in Rust: the same ★
// algorithm and workload as count_pairs.kara, with the integer sort Kāra's
// `sort` uses, `sort_unstable`.

fn count_pairs(nums1: &[i64], nums2: &[i64]) -> i64 {
    let mut d: Vec<i64> = nums1.iter().zip(nums2.iter()).map(|(a, b)| a - b).collect();
    d.sort_unstable();
    let mut lo = 0;
    let mut hi = d.len() - 1;
    let mut count: i64 = 0;
    while lo < hi {
        if d[lo] + d[hi] > 0 {
            count += (hi - lo) as i64;
            hi -= 1;
        } else {
            lo += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1885;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..20 {
        let a: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 100000).collect();
        let b: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 100000).collect();
        cases.push((a, b));
    }
    let mut check: i64 = 0;
    for call in 0..200i64 {
        let (a, b) = &cases[((check * 7 + call) % 20) as usize];
        check = (check * 31 + count_pairs(a, b)) % 1000000007;
    }
    println!("200 calls: checksum {check}");
}
