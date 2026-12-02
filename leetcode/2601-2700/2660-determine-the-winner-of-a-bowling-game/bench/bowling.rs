// LeetCode #2660: Determine the Winner of a Bowling Game -- the ★ arm in
// Rust, benched: each turn doubled when either of the player's two turns
// before it was a strike, the totals compared, and the same workload as
// bowling.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> usize {
    let a = next_random(seed);
    let b = next_random(seed);
    ((a * 32768 + b) % n) as usize
}

fn pins(seed: &mut i64) -> i64 {
    if next_random(seed) % 10 < 3 {
        10
    } else {
        next_random(seed) % 10
    }
}

fn score(pins: &[i64]) -> i64 {
    let mut total = 0;
    for i in 0..pins.len() {
        let doubled = (i >= 1 && pins[i - 1] == 10) || (i >= 2 && pins[i - 2] == 10);
        total += if doubled { 2 * pins[i] } else { pins[i] };
    }
    total
}

fn is_winner(player1: &[i64], player2: &[i64]) -> i64 {
    let a = score(player1);
    let b = score(player2);
    if a > b {
        1
    } else if b > a {
        2
    } else {
        0
    }
}

fn main() {
    let n = 200000i64;
    let mut seed = 2660i64;
    let mut one: Vec<i64> = (0..n).map(|_| pins(&mut seed)).collect();
    let mut two = one.clone();
    let mut check: i64 = 0;
    for pass in 0..150i64 {
        for _ in 0..10 {
            let i = place(&mut seed, n);
            one[i] = pins(&mut seed);
            let j = place(&mut seed, n);
            two[j] = pins(&mut seed);
        }
        let answer = is_winner(&one, &two);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    println!("150 passes over two games of 200000 turns: checksum {}", check);
}
