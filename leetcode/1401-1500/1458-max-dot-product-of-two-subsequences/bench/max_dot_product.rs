// LeetCode #1458 bench in Rust: the ★ arm (the table of the best dot
// product over each pair of prefixes, filled row by row) on the same 200
// pairs of 500 values.

fn max_dot_product(nums1: &[i32], nums2: &[i32]) -> i32 {
    let n = nums1.len();
    let m = nums2.len();
    let mut best = vec![vec![i32::MIN; m + 1]; n + 1];
    for i in 1..=n {
        for j in 1..=m {
            let pair = nums1[i - 1] * nums2[j - 1];
            let with = pair + best[i - 1][j - 1].max(0);
            best[i][j] = with.max(best[i - 1][j]).max(best[i][j - 1]);
        }
    }
    best[n][m]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1458i64;
    let mut pairs: Vec<(Vec<i32>, Vec<i32>)> = Vec::new();
    for _ in 0..200 {
        let a: Vec<i32> = (0..500).map(|_| (next_random(&mut seed) % 2001 - 1000) as i32).collect();
        let b: Vec<i32> = (0..500).map(|_| (next_random(&mut seed) % 2001 - 1000) as i32).collect();
        pairs.push((a, b));
    }
    let mut check: i64 = 0;
    for p in 0..200 {
        let (mut a, b) = pairs[p].clone();
        a[(check % 500) as usize] = (check % 2001 - 1000) as i32;
        let best = max_dot_product(&a, &b) as i64;
        check = (check * 31 + best + 1000000000) % 1000000007;
    }
    println!("200 pairs of 500 values: checksum {check}");
}
