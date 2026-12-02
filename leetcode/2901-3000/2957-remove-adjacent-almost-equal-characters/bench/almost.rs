// LeetCode #2957: Remove Adjacent Almost-Equal Characters -- Rust mirror
// of almost.kara (★): greedy, the right letter of each almost-equal pair
// changed and the scan jumping past it.

fn remove_almost_equal_characters(word: &str) -> i64 {
    let s = word.as_bytes();
    let mut changes = 0i64;
    let mut i = 1usize;
    while i < s.len() {
        if (s[i] as i64 - s[i - 1] as i64).abs() <= 1 {
            changes += 1;
            i += 2;
        } else {
            i += 1;
        }
    }
    changes
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds) = (200000, 3i64);
    let alphabet = b"abcde";
    let mut seed = 2957i64;
    let cases: Vec<String> = (0..count)
        .map(|_| (0..100).map(|_| alphabet[(next_random(&mut seed) % 5) as usize] as char).collect())
        .collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for word in &cases {
            check = (check * 31 + remove_almost_equal_characters(word) + round) % 1000000007;
        }
    }
    println!("{count} words of 100 letters, {rounds} rounds: checksum {check}");
}
