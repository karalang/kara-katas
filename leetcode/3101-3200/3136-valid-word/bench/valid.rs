// LeetCode #3136 -- the ★ arm in Rust: one pass with two flags; any
// character that is neither a letter nor a digit ends it at once.

fn is_valid(word: &str) -> bool {
    if word.len() < 3 {
        return false;
    }
    let mut vowel = false;
    let mut consonant = false;
    for c in word.chars() {
        if c.is_ascii_alphabetic() {
            if "aeiouAEIOU".contains(c) {
                vowel = true;
            } else {
                consonant = true;
            }
        } else if !c.is_ascii_digit() {
            return false;
        }
    }
    vowel && consonant
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let pools = ["aeiouAEIOUbcdxyzBCDXYZ", "aEbC0123456789", "aeIOUbcdXYZ0189@#$"];
    let mut seed = 3136i64;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..100000 {
        let pool: Vec<char> = pools[(next_random(&mut seed) % 3) as usize].chars().collect();
        let n = 1 + next_random(&mut seed) % 20;
        words.push((0..n).map(|_| pool[(next_random(&mut seed) % pool.len() as i64) as usize]).collect());
    }
    let mut check = 0i64;
    for _ in 0..50 {
        for (place, word) in words.iter().enumerate() {
            if is_valid(word) {
                check = (check * 31 + place as i64) % 1000000007;
            }
        }
    }
    println!("100000 words, 50 rounds: checksum {check}");
}
