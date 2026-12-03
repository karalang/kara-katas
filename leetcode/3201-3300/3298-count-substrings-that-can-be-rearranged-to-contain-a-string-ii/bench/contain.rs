// LeetCode #3298 -- the bench, in Rust, the same as contain.kara: counted
// by the end of the window; `short` counts the letters whose copies the
// window still lacks, and once none is short the start is pushed right
// until one is.

fn valid_substring_count(word1: &str, word2: &str) -> i64 {
    let mut lack = [0i64; 26];
    for c in word2.bytes() {
        lack[(c - b'a') as usize] += 1;
    }
    let mut short = lack.iter().filter(|&&l| l > 0).count();
    let text = word1.as_bytes();
    let mut start = 0usize;
    let mut count = 0i64;
    for &c in text.iter() {
        let c = (c - b'a') as usize;
        lack[c] -= 1;
        if lack[c] == 0 {
            short -= 1;
        }
        while short == 0 {
            let first = (text[start] - b'a') as usize;
            lack[first] += 1;
            if lack[first] > 0 {
                short += 1;
            }
            start += 1;
        }
        count += start as i64;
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
    // 10 cases of a word of 1000000 letters, the constraints' most, and a
    // word2 of 1 to 20, both over five letters, all drawn before any is
    // answered
    let mut seed = 3298i64;
    let mut cases: Vec<(String, String)> = Vec::new();
    for _ in 0..10 {
        let word1 = text_of(1000000, &mut seed);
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
    println!("10 cases of 1000000 letters: substring sum {}, checksum {}", total, check);
}
