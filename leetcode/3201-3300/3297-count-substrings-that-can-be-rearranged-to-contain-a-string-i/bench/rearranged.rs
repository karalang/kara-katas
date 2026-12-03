// LeetCode #3297 -- the bench, in Rust, the same as rearranged.kara: for
// each start the window grows until it holds every letter of word2 as
// often; every longer end works too, and the end never moves back.

fn valid_substring_count(word1: &str, word2: &str) -> i64 {
    let mut need = [0i64; 26];
    for c in word2.bytes() {
        need[(c - b'a') as usize] += 1;
    }
    let mut missing = word2.len() as i64;
    let text = word1.as_bytes();
    let n = text.len();
    let mut count = 0i64;
    let mut end = 0usize;
    for start in 0..n {
        while end < n && missing > 0 {
            let c = (text[end] - b'a') as usize;
            if need[c] > 0 {
                missing -= 1;
            }
            need[c] -= 1;
            end += 1;
        }
        if missing > 0 {
            break;
        }
        count += (n - end + 1) as i64;
        let c = (text[start] - b'a') as usize;
        need[c] += 1;
        if need[c] > 0 {
            missing += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn text_of(length: i64, seed: &mut i64) -> String {
    let mut text = String::new();
    for _ in 0..length {
        text.push((97 + next_random(seed) % 5) as u8 as char);
    }
    text
}

fn main() {
    // 90 cases of a word of 100000 letters, the constraints' most, and a
    // word2 of 1 to 20, both over five letters, all drawn before any is
    // answered
    let mut seed = 3297i64;
    let mut cases: Vec<(String, String)> = Vec::new();
    for _ in 0..90 {
        let word1 = text_of(100000, &mut seed);
        let length = 1 + next_random(&mut seed) % 20;
        let word2 = text_of(length, &mut seed);
        cases.push((word1, word2));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (word1, word2) in cases.iter() {
        let count = valid_substring_count(word1, word2);
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    println!("90 cases of 100000 letters: substring sum {}, checksum {}", total, check);
}
