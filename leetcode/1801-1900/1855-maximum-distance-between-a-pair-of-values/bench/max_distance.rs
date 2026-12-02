// LeetCode #1855: Maximum Distance Between a Pair of Values -- the bench
// in Rust: the ★ arm over 400 calls on 20 lists of 10^5 numbers, built
// once, each falling from 10^5 by 0 to 1 a step for the first ten and by
// 0 to 2 for the rest, each call's two lists drawn from the checksum so
// far. Each call is handed slices of the lists, not copies.

fn max_distance(nums1: &[i64], nums2: &[i64]) -> i64 {
    let mut best = 0;
    let mut i = 0;
    let mut j = 0;
    while i < nums1.len() && j < nums2.len() {
        if nums1[i] > nums2[j] {
            i += 1;
        } else {
            best = best.max(j as i64 - i as i64);
            j += 1;
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1855;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for l in 0..20 {
        let step = if l < 10 { 2 } else { 3 };
        let mut v = Vec::with_capacity(100000);
        let mut at = 100000i64;
        for _ in 0..100000 {
            at = (at - next_random(&mut seed) % step).max(1);
            v.push(at);
        }
        lists.push(v);
    }
    let mut check: i64 = 0;
    for call in 0..400i64 {
        let a = ((check + call) % 20) as usize;
        let b = ((check * 7 + call) % 20) as usize;
        check = (check * 31 + max_distance(&lists[a], &lists[b])) % 1000000007;
    }
    println!("400 calls: checksum {}", check);
}
