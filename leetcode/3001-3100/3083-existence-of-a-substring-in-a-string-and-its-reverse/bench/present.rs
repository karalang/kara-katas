// LeetCode #3083 bench -- the ★ arm: the two-letter pieces in a set,
// and true when any piece's mirror is there too.
use std::collections::HashSet;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn is_substring_present(s: &str) -> bool {
    let chars: Vec<char> = s.chars().collect();
    let mut pieces: HashSet<(char, char)> = HashSet::new();
    for i in 1..chars.len() {
        pieces.insert((chars[i - 1], chars[i]));
    }
    pieces.iter().any(|&(a, b)| pieces.contains(&(b, a)))
}

fn main() {
    let (count, size, rounds) = (100, 100000, 2);
    let letters: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut seed = 3083;
    let mut cases: Vec<String> = Vec::new();
    for c in 0..count {
        let s: String = (0..size)
            .map(|i| if c % 2 == 0 { letters[i % 26] } else { letters[(next_random(&mut seed) % 26) as usize] })
            .collect();
        cases.push(s);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for s in cases.iter() {
            check = (check * 31 + is_substring_present(s) as i64 + 1 + round) % 1000000007;
        }
    }
    println!("{} strings of {} letters, {} rounds: checksum {}", count, size, rounds, check);
}
