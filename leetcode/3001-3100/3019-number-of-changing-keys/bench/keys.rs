// LeetCode #3019: Number of Changing Keys -- the bench twin of
// keys.kara: the string lowered once, and every pair of neighbours that
// differ counted, `windows(2)` over its bytes.
fn count_key_changes(s: &str) -> i64 {
    s.to_lowercase().as_bytes().windows(2).filter(|w| w[0] != w[1]).count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n, rounds) = (100000, 100, 10i64);
    let letters: Vec<char> = "abcABC".chars().collect();
    let mut seed = 3019;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..count {
        strings.push((0..n).map(|_| letters[(next_random(&mut seed) % 6) as usize]).collect());
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for s in strings.iter() {
            check = (check * 31 + count_key_changes(s) + round) % 1000000007;
        }
    }
    println!("{} strings of {} letters, {} rounds: checksum {}", count, n, rounds, check);
}
