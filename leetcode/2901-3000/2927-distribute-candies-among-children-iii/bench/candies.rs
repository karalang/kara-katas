// LeetCode #2927: Distribute Candies Among Children III -- the bench's
// Rust mirror (see candies.kara).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn distribute_candies(n: i64, limit: i64) -> i64 {
    let mut ways = 0;
    let picks = [1i64, 3, 3, 1];
    for k in 0..4 {
        let rest = n - k as i64 * (limit + 1);
        if rest < 0 {
            break;
        }
        let free = (rest + 2) * (rest + 1) / 2;
        if k % 2 == 0 {
            ways += picks[k] * free;
        } else {
            ways -= picks[k] * free;
        }
    }
    ways
}

fn main() {
    let (count, rounds) = (200000usize, 50i64);
    let mut seed = 2927i64;
    let mut cases: Vec<(i64, i64)> = Vec::new();
    for c in 0..count {
        let hi = next_random(&mut seed);
        let n = 1 + (hi * 32768 + next_random(&mut seed)) % 100000000;
        let limit = if c % 2 == 0 {
            let hi = next_random(&mut seed);
            1 + (hi * 32768 + next_random(&mut seed)) % 100000000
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
