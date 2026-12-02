// LeetCode #2000: Reverse Prefix of Word -- bench, the ★ arm in Rust

fn reverse_prefix(word: &str, ch: char) -> String {
    let mut letters: Vec<char> = word.chars().collect();
    if let Some(found) = letters.iter().position(|&c| c == ch) {
        let mut i = 0;
        let mut j = found;
        while i < j {
            letters.swap(i, j);
            i += 1;
            j -= 1;
        }
    }
    letters.into_iter().collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let alphabet: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut seed = 2000;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..10 {
        words.push((0..250).map(|_| alphabet[(next_random(&mut seed) % 26) as usize]).collect());
    }
    let mut check: i64 = 0;
    for _ in 0..1000000 {
        let got = reverse_prefix(&words[(check % 10) as usize], alphabet[(check % 26) as usize]);
        check = (check * 31 + got.as_bytes()[(check % 250) as usize] as i64) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
