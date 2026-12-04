// LeetCode #3316 -- the bench, in Rust, the same as removals.kara: one
// row over the pattern, best[j] the most targets removed from the
// letters read so far while they still hold the first j letters of the
// pattern; a letter is skipped, and removed if it is a target, or used
// for the next letter of the pattern, j running down.

fn max_removals(source: &str, pattern: &str, targets: &Vec<i64>) -> i64 {
    let s = source.as_bytes();
    let p = pattern.as_bytes();
    let n = s.len();
    let m = p.len();
    let mut target = vec![false; n];
    for &i in targets.iter() {
        target[i as usize] = true;
    }
    let none = -1i64;
    let mut best = vec![none; m + 1];
    best[0] = 0;
    for i in 0..n {
        let gain = if target[i] { 1 } else { 0 };
        for j in (0..m + 1).rev() {
            let mut value = none;
            if best[j] != none {
                value = best[j] + gain;
            }
            if j > 0 && s[i] == p[j - 1] && best[j - 1] != none {
                value = value.max(best[j - 1]);
            }
            best[j] = value;
        }
    }
    best[m]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn case_of(n: i64, m: i64, letters: i64, percent: i64, seed: &mut i64) -> (String, String, Vec<i64>) {
    let mut source = String::new();
    for _ in 0..n {
        source.push((b'a' + (next_random(seed) % letters) as u8) as char);
    }
    let text: Vec<char> = source.chars().collect();
    let mut kept = vec![false; n as usize];
    let mut chosen = 0;
    while chosen < m {
        let i = (next_random(seed) % n) as usize;
        if !kept[i] {
            kept[i] = true;
            chosen += 1;
        }
    }
    let mut pattern = String::new();
    for i in 0..n as usize {
        if kept[i] {
            pattern.push(text[i]);
        }
    }
    let targets: Vec<i64> = (0..n).filter(|_| next_random(seed) % 100 < percent).collect();
    (source, pattern, targets)
}

fn main() {
    // 30 sources of 3000 letters, the constraints' most, from the first 4,
    // each with a pattern of 400 of its letters and each place a target
    // with chance 1 in 2, all drawn before any is answered
    let mut seed = 3316i64;
    let cases: Vec<(String, String, Vec<i64>)> = (0..30).map(|_| case_of(3000, 400, 4, 50, &mut seed)).collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for (source, pattern, targets) in cases.iter() {
        let answer = max_removals(source, pattern, targets);
        total += answer;
        check = (check * 31 + answer + 1) % 1000000007;
    }
    println!("{} sources of 3000 letters: sum {}, checksum {}", cases.len(), total, check);
}
