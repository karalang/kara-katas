// LeetCode #1879: Minimum XOR Sum of Two Arrays -- the bench in Rust: the
// same ★ algorithm and workload as minimum_xor_sum.kara.

fn minimum_xor_sum(nums1: &[i64], nums2: &[i64]) -> i64 {
    let n = nums1.len();
    let full = 1usize << n;
    let mut best = vec![i64::MAX; full];
    best[0] = 0;
    for mask in 1..full {
        let i = mask.count_ones() as usize - 1;
        for j in 0..n {
            if mask & (1 << j) != 0 {
                best[mask] = best[mask].min(best[mask ^ (1 << j)] + (nums1[i] ^ nums2[j]));
            }
        }
    }
    best[full - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1879;
    let mut lefts: Vec<Vec<i64>> = Vec::new();
    let mut rights: Vec<Vec<i64>> = Vec::new();
    for _ in 0..50 {
        let mut a = Vec::new();
        let mut b = Vec::new();
        for _ in 0..14 {
            a.push(next_random(&mut seed) % 10000001);
            b.push(next_random(&mut seed) % 10000001);
        }
        lefts.push(a);
        rights.push(b);
    }
    let mut check: i64 = 0;
    for call in 0..400i64 {
        let k = ((check * 7 + call) % 50) as usize;
        check = (check * 31 + minimum_xor_sum(&lefts[k], &rights[k])) % 1000000007;
    }
    println!("400 calls: checksum {check}");
}
