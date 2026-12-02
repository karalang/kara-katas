// LeetCode #3065 -- the bench twin of ops.kara in Rust.

fn min_operations(nums: &[i64], k: i64) -> i64 {
    nums.iter().filter(|&&v| v < k).count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (20000usize, 50, 20i64);
    let mut seed = 3065;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    let mut ks: Vec<i64> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..size)
            .map(|_| {
                let hi = next_random(&mut seed);
                1 + (hi * 32768 + next_random(&mut seed)) % 1000000
            })
            .collect();
        cases.push(nums);
        ks.push(1 + next_random(&mut seed) % 980000);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for c in 0..count {
            let ops = min_operations(&cases[c], ks[c] + round * 1000);
            check = (check * 31 + ops + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, size, rounds, check);
}
