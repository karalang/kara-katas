// LeetCode #2952: Minimum Number of Coins to be Added -- Rust mirror of
// coins.kara (★): greedy over the coins sorted, a coin of reach + 1
// added whenever the next coin leaves a gap.

fn minimum_added_coins(coins: &[i64], target: i64) -> i64 {
    let mut sorted = coins.to_vec();
    sorted.sort();
    let (mut reach, mut added, mut i) = (0i64, 0i64, 0usize);
    while reach < target {
        if i < sorted.len() && sorted[i] <= reach + 1 {
            reach += sorted[i];
            i += 1;
        } else {
            reach += reach + 1;
            added += 1;
        }
    }
    added
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (20000, 10i64);
    let mut seed = 2952i64;
    let mut cases: Vec<(Vec<i64>, i64)> = Vec::new();
    for _ in 0..count {
        let coins: Vec<i64> = (0..500)
            .map(|_| {
                let a = next_random(&mut seed);
                1 + (a * 32768 + next_random(&mut seed)) % 100000
            })
            .collect();
        let a = next_random(&mut seed);
        let target = 1 + (a * 32768 + next_random(&mut seed)) % 1000000000;
        cases.push((coins, target));
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for (coins, target) in &cases {
            check = (check * 31 + minimum_added_coins(coins, *target) + round) % 1000000007;
        }
    }
    println!("{count} purses of 500 coins, {rounds} rounds: checksum {check}");
}
