// LeetCode #3340 -- the bench in Rust, the ★ arm: one pass over the
// digits, each added when its index is even and taken off when it is
// odd: the string is balanced when the two sums cancel.

fn is_balanced(num: &String) -> bool {
    let mut difference: i64 = 0;
    for (i, b) in num.bytes().enumerate() {
        let digit = (b - b'0') as i64;
        if i % 2 == 0 {
            difference += digit;
        } else {
            difference -= digit;
        }
    }
    difference == 0
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_digits(seed: &mut i64, n: i64, top: i64) -> String {
    let digits = "0123456789";
    let mut parts: Vec<String> = Vec::new();
    for _ in 0..n {
        let at = (next_random(seed) % top) as usize;
        parts.push(digits[at..at + 1].to_string());
    }
    parts.join("")
}

fn main() {
    // 800000 strings of 100 digits, the constraints' most, all cut before
    // any is answered from a run of 4000100 random digits, each string
    // starting 5 digits after the last
    let mut seed: i64 = 3340;
    let pool = random_digits(&mut seed, 4000100, 10);
    let strings: Vec<String> = (0..800000).map(|i| pool[5 * i..5 * i + 100].to_string()).collect();
    let mut balanced = 0;
    let mut check: i64 = 0;
    for num in &strings {
        let answer = is_balanced(num);
        if answer {
            balanced += 1;
        }
        check = (check * 31 + if answer { 1 } else { 2 }) % 1000000007;
    }
    println!("{} strings of 100 digits: {} balanced, checksum {}", strings.len(), balanced, check);
}
