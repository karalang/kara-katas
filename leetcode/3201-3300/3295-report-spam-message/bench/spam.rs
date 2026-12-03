// LeetCode #3295 -- the bench, in Rust, the same as spam.kara: the banned
// words in a set, and the message words counted against it, stopping at
// the second match.
use std::collections::HashSet;

fn report_spam(message: &Vec<String>, banned_words: &Vec<String>) -> bool {
    let mut banned: HashSet<String> = HashSet::new();
    for word in banned_words.iter() {
        banned.insert(word.clone());
    }
    let mut matches = 0;
    for word in message.iter() {
        if banned.contains(word) {
            matches += 1;
            if matches == 2 {
                return true;
            }
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn word_of(low: i64, high: i64, letters: i64, seed: &mut i64) -> String {
    let length = low + next_random(seed) % (high - low + 1);
    let mut word = String::new();
    for _ in 0..length {
        word.push((97 + next_random(seed) % letters) as u8 as char);
    }
    word
}

fn main() {
    // 28 cases of 100000 message words and 100000 banned words, the
    // constraints' most, the message picked from the first half of a pool
    // of 50000 words of 6 to 15 letters and the banned words from the
    // second, then 0, 1 or 2 banned words copied into the message, all
    // drawn before any is answered; each asked both ways round, in 2
    // rounds
    let mut seed = 3295i64;
    let pool: Vec<String> = (0..50000).map(|_| word_of(6, 15, 26, &mut seed)).collect();
    let mut cases: Vec<(Vec<String>, Vec<String>)> = Vec::new();
    for _ in 0..28 {
        let mut message: Vec<String> = (0..100000).map(|_| pool[(next_random(&mut seed) % 25000) as usize].clone()).collect();
        let banned: Vec<String> = (0..100000).map(|_| pool[(25000 + next_random(&mut seed) % 25000) as usize].clone()).collect();
        for _ in 0..next_random(&mut seed) % 3 {
            let high = next_random(&mut seed);
            let low = next_random(&mut seed);
            let at = ((high * 32768 + low) % 100000) as usize;
            message[at] = banned[(next_random(&mut seed) % 100000) as usize].clone();
        }
        cases.push((message, banned));
    }
    let mut spam = 0i64;
    let mut check = 0i64;
    for _ in 0..2 {
        for (message, banned) in cases.iter() {
            for verdict in [report_spam(message, banned), report_spam(banned, message)] {
                let v = if verdict { 1 } else { 0 };
                spam += v;
                check = (check * 31 + v + 1) % 1000000007;
            }
        }
    }
    println!("28 cases of 100000 words, both ways, 2 rounds: {} spam, checksum {}", spam, check);
}
