// LeetCode #2929: Distribute Candies Among Children II -- the bench's
// Rust mirror (see candies.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn distribute_candies(n: i64, limit: i64) -> i64 {
    let mut ways = 0;
    for a in 0..=n.min(limit) {
        let s = n - a;
        let low = (s - limit).max(0);
        let high = s.min(limit);
        if low <= high {
            ways += high - low + 1;
        }
    }
    ways
}

fn main() {
    let (count, rounds) = (200usize, 2i64);
    let mut seed = 2929i64;
    let mut cases: Vec<(i64, i64)> = Vec::new();
    for c in 0..count {
        let hi = next_random(&mut seed);
        let n = 1 + (hi * 32768 + next_random(&mut seed)) % 1000000;
        let limit = if c % 2 == 0 {
            let hi = next_random(&mut seed);
            1 + (hi * 32768 + next_random(&mut seed)) % 1000000
        } else {
            (n / 3 + next_random(&mut seed) % 1000 - 500).max(1)
        };
        cases.push((n, limit));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for &(n, limit) in &cases {
            check = (check * 31 + distribute_candies(n, limit) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{count} cases, {rounds} rounds: checksum {check}");
}
