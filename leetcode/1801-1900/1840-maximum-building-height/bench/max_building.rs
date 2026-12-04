// LeetCode #1840: Maximum Building Height -- the bench in Rust: the ★ arm over
// 100 calls on the first 50000 to 99999 of one list of 10^5 restrictions on
// 10^9 buildings, built once out of order, with limits up to 10^9, each
// run's length drawn from the checksum so far. Each call copies its run, a
// list of two-number lists, as the arm takes its list by value.

fn max_building(n: i64, restrictions: Vec<Vec<i64>>) -> i64 {
    let mut limits: Vec<(i64, i64)> = restrictions.iter().map(|r| (r[0], r[1])).collect();
    limits.push((1, 0));
    limits.sort();
    let m = limits.len();
    for i in 1..m {
        let gap = limits[i].0 - limits[i - 1].0;
        limits[i].1 = limits[i].1.min(limits[i - 1].1 + gap);
    }
    for i in (0..m - 1).rev() {
        let gap = limits[i + 1].0 - limits[i].0;
        limits[i].1 = limits[i].1.min(limits[i + 1].1 + gap);
    }
    let mut best = 0;
    for i in 1..m {
        let (left, low) = limits[i - 1];
        let (right, high) = limits[i];
        let gap = right - left;
        let peak = low.max(high) + (gap - (low - high).abs()) / 2;
        best = best.max(peak);
    }
    let (last, height) = limits[m - 1];
    best.max(height + n - last)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1840;
    let mut base: Vec<Vec<i64>> = Vec::new();
    for k in 0..100000i64 {
        let slot = k * 7919 % 100000;
        let id = 2 + slot * 9999 + next_random(&mut seed) % 9999;
        let hi = next_random(&mut seed);
        base.push(vec![id, (hi * 32768 + next_random(&mut seed)) % 1000000001]);
    }
    let mut check: i64 = 0;
    for call in 0..100 {
        let n = (50000 + (check + call) % 50000) as usize;
        check = (check * 31 + max_building(1000000000, base[..n].to_vec())) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
