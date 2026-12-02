// LeetCode #3029: Minimum Time to Revert Word to Initial State I -- the
// bench twin of revert.kara: the first t whose rest after t * k letters
// is the word's own start, or which leaves nothing.
fn minimum_time_to_initial_state(word: &str, k: usize) -> i64 {
    let letters: Vec<char> = word.chars().collect();
    let n = letters.len();
    let mut t = 1;
    while t * k < n && letters[t * k..] != letters[..n - t * k] {
        t += 1;
    }
    t as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (200000, 50, 10i64);
    let mut seed = 3029;
    let letters = ['a', 'b'];
    let mut cases: Vec<(String, usize)> = Vec::new();
    for _ in 0..count {
        let word: String = (0..n).map(|_| letters[(next_random(&mut seed) % 2) as usize]).collect();
        let k = (1 + next_random(&mut seed) % 5) as usize;
        cases.push((word, k));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (word, k) in cases.iter() {
            check = (check * 31 + minimum_time_to_initial_state(word, *k) + round) % 1000000007;
        }
    }
    println!("{} words of {} letters, {} rounds: checksum {}", count, n, rounds, check);
}
