// LeetCode #3330 -- the bench in Rust, the ★ arm: the word itself, and
// one more possible original for each letter equal to the one before it.
// Every 100-letter word of a text of 1000000 letters, each copied out
// into a `String` as the ★ arm's `substring` does.

fn possible_string_count(word: &str) -> i64 {
    let bytes = word.as_bytes();
    let mut count = 1;
    for i in 1..bytes.len() {
        if bytes[i] == bytes[i - 1] {
            count += 1;
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_word(seed: &mut i64, n: i64, top: i64) -> String {
    let letters = "abcdefghijklmnopqrstuvwxyz";
    let mut parts: Vec<String> = Vec::new();
    for _ in 0..n {
        let at = (next_random(seed) % top) as usize;
        parts.push(letters[at..at + 1].to_string());
    }
    parts.join("")
}

fn main() {
    // a text of 1000000 letters from the first 3, drawn at random, and
    // every word of 100 letters in it, the constraints' most, each copied
    // out and counted
    let mut seed: i64 = 3330;
    let text = random_word(&mut seed, 1000000, 3);
    let (mut words, mut total, mut check) = (0i64, 0i64, 0i64);
    for i in 0..text.len() - 99 {
        let word = text[i..i + 100].to_string();
        let count = possible_string_count(&word);
        words += 1;
        total += count;
        check = (check * 31 + count) % 1000000007;
    }
    println!("{} words of 100 letters: sum {}, checksum {}", words, total, check);
}
