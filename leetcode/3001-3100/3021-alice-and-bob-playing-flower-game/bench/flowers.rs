// LeetCode #3021: Alice and Bob Playing Flower Game -- the bench twin of
// flowers.kara: half the n * m pairs, rounded down, have an odd sum.
fn flower_game(n: i64, m: i64) -> i64 {
    n * m / 2
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (1000000, 10i64);
    let mut seed = 3021;
    let mut games: Vec<(i64, i64)> = Vec::new();
    for _ in 0..count {
        let n = 1 + next_random(&mut seed) % 100000;
        let m = 1 + next_random(&mut seed) % 100000;
        games.push((n, m));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for &(n, m) in games.iter() {
            check = (check * 31 + flower_game(n, m) + round) % 1000000007;
        }
    }
    println!("{} games, {} rounds: checksum {}", count, rounds, check);
}
