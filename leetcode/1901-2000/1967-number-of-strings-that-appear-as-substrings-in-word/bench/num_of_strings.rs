// LeetCode #1967 bench: 100 words of 100 letters from `ab` drawn once, each
// with 100 patterns, 50 pieces of the word and 50 random strings of up to
// 100 letters; then 20000 calls of the ★ arm, each on the word and patterns
// the checksum so far picks.

fn num_of_strings(patterns: &[String], word: &str) -> i64 {
    // each pattern tested with `contains`, the patterns that pass counted
    patterns.iter().filter(|p| word.contains(p.as_str())).count() as i64
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_word(seed: &mut i64, n: i64) -> String {
    let mut w = String::new();
    for _ in 0..n {
        w.push((b'a' + (next_random(seed) % 2) as u8) as char);
    }
    w
}

fn main() {
    let mut seed = 1967;
    let mut words: Vec<String> = Vec::new();
    let mut sets: Vec<Vec<String>> = Vec::new();
    for _ in 0..100 {
        let word = random_word(&mut seed, 100);
        let mut patterns: Vec<String> = Vec::new();
        for _ in 0..50 {
            let i = next_random(&mut seed) % 100;
            let j = i + 1 + next_random(&mut seed) % (100 - i);
            patterns.push(word[i as usize..j as usize].to_string());
        }
        for _ in 0..50 {
            let len = 1 + next_random(&mut seed) % 100;
            patterns.push(random_word(&mut seed, len));
        }
        words.push(word);
        sets.push(patterns);
    }
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let k = (check % 100) as usize;
        check = (check * 31 + num_of_strings(&sets[k], &words[k])) % 1000000007;
    }
    println!("20000 calls: checksum {}", check);
}
