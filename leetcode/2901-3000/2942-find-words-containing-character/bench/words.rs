// LeetCode #2942 bench -- mirror of words.kara: each word asked whether
// it contains the letter.
fn find_words_containing(words: &[String], x: char) -> Vec<i64> {
    let mut found: Vec<i64> = Vec::new();
    for (i, word) in words.iter().enumerate() {
        if word.contains(x) {
            found.push(i as i64);
        }
    }
    found
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn letter(i: i64) -> char {
    (b'a' + i as u8) as char
}

fn main() {
    let count = 4000;
    let rounds = 50;
    let mut seed = 2942;
    let mut cases: Vec<(Vec<String>, char)> = Vec::new();
    for _ in 0..count {
        let words: Vec<String> = (0..50).map(|_| (0..50).map(|_| letter(next_random(&mut seed) % 26)).collect()).collect();
        let x = letter(next_random(&mut seed) % 26);
        cases.push((words, x));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (words, x) in cases.iter() {
            check = (check * 31 + find_words_containing(words, *x).len() as i64 + round) % 1000000007;
        }
    }
    println!("{} cases of 50 words, {} rounds: checksum {}", count, rounds, check);
}
