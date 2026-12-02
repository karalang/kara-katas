// LeetCode #2938 bench -- mirror of steps.kara: walking the row, each
// white ball adds the black balls seen so far.
fn minimum_steps(s: &str) -> i64 {
    let mut black = 0;
    let mut steps = 0;
    for c in s.chars() {
        if c == '1' {
            black += 1;
        } else {
            steps += black;
        }
    }
    steps
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 40;
    let rounds = 30;
    let mut seed = 2938;
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let chance = 1 + next_random(&mut seed) % 99;
        let s: String = (0..100000).map(|_| if next_random(&mut seed) % 100 < chance { '1' } else { '0' }).collect();
        cases.push(s);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for s in cases.iter() {
            check = (check * 31 + minimum_steps(s) + round) % 1000000007;
        }
    }
    println!("{} rows of 100000, {} rounds: checksum {}", count, rounds, check);
}
