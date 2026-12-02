// LeetCode #2588: Count the Number of Beautiful Subarrays -- the ★ arm in
// Rust, benched: the same prefix XORs counted in a std HashMap (SipHash,
// as Kāra's Map) and the same workload as beautiful.kara.

use std::collections::HashMap;

fn beautiful_subarrays(nums: &[i64]) -> i64 {
    let mut seen: HashMap<i64, i64> = HashMap::new();
    seen.insert(0, 1);
    let mut prefix = 0;
    let mut count = 0;
    for &x in nums.iter() {
        prefix ^= x;
        let earlier = *seen.get(&prefix).unwrap_or(&0);
        count += earlier;
        seen.insert(prefix, earlier + 1);
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    hi * 32768 + next_random(seed)
}

fn main() {
    let mut seed = 2588;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4 {
        arrays.push((0..100000).map(|_| next_random(&mut seed) % 1024).collect());
    }
    let count = arrays.len();
    let mut check: i64 = 0;
    for pass in 0..30i64 {
        for a in 0..count {
            let at = (wide(&mut seed) % 100000) as usize;
            arrays[a][at] = next_random(&mut seed) % 1024;
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + beautiful_subarrays(&arrays[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("30 passes over 4 arrays of 100000 values: checksum {}", check);
}
