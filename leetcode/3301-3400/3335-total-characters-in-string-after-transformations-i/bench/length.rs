// LeetCode #3335 -- the bench in Rust, the ★ arm: a count for each
// letter, moved on one transformation at a time: every letter's count
// goes to the next letter, and the `z`s become as many `a`s and as many
// `b`s besides. The length is the sum of the counts at the end.

const MOD: i64 = 1000000007;

fn length_after_transformations(s: &String, t: i64) -> i64 {
    let mut count: [i64; 26] = [0; 26];
    for b in s.bytes() {
        count[(b - b'a') as usize] += 1;
    }
    for _ in 0..t {
        let mut next: [i64; 26] = [0; 26];
        for c in 0..25 {
            next[c + 1] = count[c];
        }
        next[0] = count[25];
        next[1] = (next[1] + count[25]) % MOD;
        count = next;
    }
    count.iter().fold(0, |sum, &c| (sum + c) % MOD)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_word(seed: &mut i64, n: i64, low: i64) -> String {
    let letters = "abcdefghijklmnopqrstuvwxyz";
    let mut parts: Vec<String> = Vec::new();
    for _ in 0..n {
        let at = (low + next_random(seed) % (26 - low)) as usize;
        parts.push(letters[at..at + 1].to_string());
    }
    parts.join("")
}

fn main() {
    // 54 words of 100000 letters with 100000 transformations, the
    // constraints' most, all drawn before any is answered, each from a
    // low letter of `a` to `y` to `z`
    let mut seed: i64 = 3335;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..54 {
        let low = next_random(&mut seed) % 25;
        words.push(random_word(&mut seed, 100000, low));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for s in &words {
        let length = length_after_transformations(s, 100000);
        total += length;
        check = (check * 31 + length) % 1000000007;
    }
    println!("{} words of 100000 letters: sum {}, checksum {}", words.len(), total, check);
}
