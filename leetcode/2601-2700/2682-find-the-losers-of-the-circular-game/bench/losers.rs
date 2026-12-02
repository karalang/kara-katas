// LeetCode #2682: Find the Losers of the Circular Game -- benchmark. The
// ★ arm's game: the ball followed round the circle, each friend who gets
// it marked, until it reaches one already marked. The same workload as
// losers.kara.

fn circular_game_losers(n: i64, k: i64) -> Vec<i64> {
    let mut got = vec![false; n as usize];
    let mut at = 0i64;
    let mut turn = 1i64;
    while !got[at as usize] {
        got[at as usize] = true;
        at = (at + turn * k) % n;
        turn += 1;
    }
    let mut losers = Vec::new();
    for f in 0..n {
        if !got[f as usize] {
            losers.push(f + 1);
        }
    }
    losers
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2682;
    let mut check = 0i64;
    for n in 1..3001 {
        for _ in 0..30 {
            let k = next_random(&mut seed) % n + 1;
            let losers = circular_game_losers(n, k);
            let sum: i64 = losers.iter().sum();
            check = (check * 1009 + losers.len() as i64 * 7 + sum) % 1000000007;
        }
    }
    println!("90000 games of up to 3000 friends: checksum {}", check);
}
