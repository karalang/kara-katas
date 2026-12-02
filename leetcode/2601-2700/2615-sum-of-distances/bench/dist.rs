// LeetCode #2615: Sum of Distances -- the ★ arm in Rust, benched: the
// indices grouped by value in a `HashMap`, each group answered from the
// sums before and after each place, and the same workload as dist.kara.

use std::collections::HashMap;

fn distance(nums: &[i64]) -> Vec<i64> {
    let mut groups: HashMap<i64, Vec<i64>> = HashMap::new();
    for (i, &x) in nums.iter().enumerate() {
        groups.entry(x).or_insert_with(Vec::new).push(i as i64);
    }
    let mut answer = vec![0i64; nums.len()];
    for places in groups.values() {
        let mut after: i64 = places.iter().sum();
        let mut before = 0i64;
        let m = places.len() as i64;
        for (k, &p) in places.iter().enumerate() {
            let k = k as i64;
            after -= p;
            answer[p as usize] = p * k - before + after - p * (m - k - 1);
            before += p;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n = 50000i64;
    let mut seed = 2615i64;
    let mut nums: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 1000 + 1).collect();
    let mut check = 0i64;
    for pass in 0..200i64 {
        for _ in 0..50 {
            let hi = next_random(&mut seed);
            let at = (hi * 32768 + next_random(&mut seed)) % n;
            nums[at as usize] = next_random(&mut seed) % 1000 + 1;
        }
        let total: i64 = distance(&nums).iter().sum();
        check = (check * 31 + total % 1000000007 + pass) % 1000000007;
    }
    println!("200 passes over 50000 numbers: checksum {}", check);
}
