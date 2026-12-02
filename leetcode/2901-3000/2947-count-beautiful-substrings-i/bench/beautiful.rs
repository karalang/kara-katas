// LeetCode #2947: Count Beautiful Substrings I -- Rust mirror of
// beautiful.kara (★): every start, the substring grown one letter at a
// time with its vowels and consonants counted as it goes.

fn is_vowel(c: u8) -> bool {
    c == b'a' || c == b'e' || c == b'i' || c == b'o' || c == b'u'
}

fn beautiful_substrings(s: &str, k: i64) -> i64 {
    let bytes = s.as_bytes();
    let n = bytes.len();
    let mut count = 0;
    for start in 0..n {
        let mut vowels: i64 = 0;
        let mut consonants: i64 = 0;
        for end in start..n {
            if is_vowel(bytes[end]) {
                vowels += 1;
            } else {
                consonants += 1;
            }
            if vowels == consonants && vowels * consonants % k == 0 {
                count += 1;
            }
        }
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 120;
    let rounds = 3;
    let alphabet: Vec<char> = "abecidofug".chars().collect();
    let mut seed = 2947;
    let mut cases: Vec<(String, i64)> = Vec::new();
    for _ in 0..count {
        let text: String = (0..1000).map(|_| alphabet[(next_random(&mut seed) % 10) as usize]).collect();
        let k = 1 + next_random(&mut seed) % 100;
        cases.push((text, k));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (text, k) in cases.iter() {
            check = (check * 31 + beautiful_substrings(text, *k) + round) % 1000000007;
        }
    }
    println!("{count} strings of 1000 letters, {rounds} rounds: checksum {check}");
}
