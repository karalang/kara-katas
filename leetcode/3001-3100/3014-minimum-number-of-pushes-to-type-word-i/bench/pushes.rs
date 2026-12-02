// LeetCode #3014: Minimum Number of Pushes to Type Word I -- the bench
// twin of pushes.kara: the i-th letter, from 0, costs i / 8 + 1 pushes.
fn minimum_pushes(word: &str) -> i64 {
    (0..word.len() as i64).map(|i| i / 8 + 1).sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (200000, 20);
    let alphabet: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut seed = 3014;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..count {
        let start = next_random(&mut seed) % 26;
        let n = 1 + next_random(&mut seed) % 26;
        words.push((0..n).map(|i| alphabet[((start + i) % 26) as usize]).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for word in words.iter() {
            check = (check * 31 + minimum_pushes(word) + round) % 1000000007;
        }
    }
    println!("{} words, {} rounds: checksum {}", count, rounds, check);
}
