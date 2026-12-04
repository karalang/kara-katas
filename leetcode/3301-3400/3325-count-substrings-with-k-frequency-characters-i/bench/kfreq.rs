// LeetCode #3325 -- the bench in Rust, the ★ arm: one sliding window; for
// each end, the start moves on while the end's letter occurs k times in
// the window, and every start before it is counted. 640 words of 3000
// letters, 20 questions each.

fn number_of_substrings(s: &str, k: i64) -> i64 {
    let bytes = s.as_bytes();
    let mut count: Vec<i64> = vec![0; 26];
    let mut left = 0usize;
    let mut total = 0i64;
    for &c in bytes {
        count[(c - b'a') as usize] += 1;
        while count[(c - b'a') as usize] >= k {
            count[(bytes[left] - b'a') as usize] -= 1;
            left += 1;
        }
        total += left as i64;
    }
    total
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
    // 640 words of 3000 letters, the constraints' most, each from the
    // first 1 to 26 letters, each asked for 20 values of k from 1 to 100,
    // all drawn before any is answered
    let mut seed: i64 = 3325;
    let mut cases: Vec<(String, Vec<i64>)> = Vec::new();
    for _ in 0..640 {
        let top = 1 + next_random(&mut seed) % 26;
        let s = random_word(&mut seed, 3000, top);
        let ks: Vec<i64> = (0..20).map(|_| 1 + next_random(&mut seed) % 100).collect();
        cases.push((s, ks));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (s, ks) in &cases {
        for &k in ks {
            let count = number_of_substrings(s, k);
            total += count;
            check = (check * 31 + count) % 1000000007;
        }
    }
    println!("{} words of 3000 letters, 20 questions each: sum {}, checksum {}", cases.len(), total, check);
}
