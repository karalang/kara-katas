// bench: LeetCode #1935 Maximum Number of Words You Can Type, the ★ arm in
// Rust, with std's `HashSet<char>`. The same workload as
// can_be_typed_words.kara.
use std::collections::HashSet;

fn can_be_typed_words(text: &str, broken_letters: &str) -> i64 {
    let broken: HashSet<char> = broken_letters.chars().collect();
    text.split(' ').filter(|w| !w.chars().any(|c| broken.contains(&c))).count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_text(seed: &mut i64, most: i64, longest: i64, m: i64) -> String {
    let mut words: Vec<String> = Vec::new();
    let mut len = 0;
    loop {
        let room = if len == 0 { most } else { most - len - 1 };
        if room < 1 {
            break;
        }
        let n = (1 + next_random(seed) % longest).min(room);
        let w: String = (0..n).map(|_| (b'a' + (next_random(seed) % m) as u8) as char).collect();
        len += if len == 0 { n } else { n + 1 };
        words.push(w);
    }
    words.join(" ")
}

fn random_broken(seed: &mut i64, k: i64) -> String {
    let mut letters: Vec<char> = (0..26u8).map(|i| (b'a' + i) as char).collect();
    for i in (1..26).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        letters.swap(i, j);
    }
    letters[..k as usize].iter().collect()
}

fn main() {
    let mut seed = 1935i64;
    let texts: Vec<String> = (0..10).map(|_| random_text(&mut seed, 10000, 7, 26)).collect();
    let mut check = 0i64;
    for _ in 0..5000 {
        let broken = random_broken(&mut seed, check % 9);
        check = (check * 31 + can_be_typed_words(&texts[(check % 10) as usize], &broken) + 1) % 1000000007;
    }
    println!("5000 calls: checksum {check}");
}
