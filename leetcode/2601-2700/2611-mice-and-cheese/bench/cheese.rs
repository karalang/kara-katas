// LeetCode #2611: Mice and Cheese -- the ★ arm in Rust, benched: every
// cheese to the second mouse, the k largest gains moved to the first, and
// the same workload as cheese.kara.

fn mice_and_cheese(reward1: &[i64], reward2: &[i64], k: i64) -> i64 {
    let mut gains: Vec<i64> = Vec::new();
    let mut total = 0;
    for i in 0..reward1.len() {
        total += reward2[i];
        gains.push(reward1[i] - reward2[i]);
    }
    gains.sort();
    for gain in gains.iter().rev().take(k as usize) {
        total += gain;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 100000;
    let mut seed: i64 = 2611;
    let mut reward1: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 1000 + 1).collect();
    let mut reward2: Vec<i64> = (0..n).map(|_| next_random(&mut seed) % 1000 + 1).collect();
    let mut check: i64 = 0;
    for pass in 0..100 {
        for _ in 0..10 {
            let hi = next_random(&mut seed);
            let i = ((hi * 32768 + next_random(&mut seed)) % n) as usize;
            reward1[i] = next_random(&mut seed) % 1000 + 1;
            reward2[i] = next_random(&mut seed) % 1000 + 1;
        }
        let hi = next_random(&mut seed);
        let k = (hi * 32768 + next_random(&mut seed)) % (n + 1);
        check = (check * 31 + mice_and_cheese(&reward1, &reward2, k) + pass) % 1000000007;
    }
    println!("100 passes over 100000 cheeses: checksum {}", check);
}
