// LeetCode #3096 bench -- the ★ arm's mirror: the run's total of +1 and
// -1, then Alice's running score against the total minus it.

fn minimum_levels(possible: &[i64]) -> i64 {
    let total: i64 = possible.iter().map(|p| 2 * p - 1).sum();
    let mut alice = 0;
    for i in 0..possible.len() - 1 {
        alice += 2 * possible[i] - 1;
        if alice > total - alice {
            return i as i64 + 1;
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (runs, n) = (20i64, 1000000usize);
    let mut seed: i64 = 3096;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for r in 0..runs {
        // possible with chance 40 to 78 in 100, rising with the run
        let chance = 40 + 2 * r;
        cases.push((0..n).map(|_| if next_random(&mut seed) % 100 < chance { 1 } else { 0 }).collect());
    }
    let mut check: i64 = 0;
    for possible in cases.iter() {
        check = (check * 31 + minimum_levels(possible) + 1) % 1000000007;
    }
    println!("{} runs of {} levels: checksum {}", runs, n, check);
}
