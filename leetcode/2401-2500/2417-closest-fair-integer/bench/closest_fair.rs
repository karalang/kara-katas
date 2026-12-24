// LeetCode #2417 bench -- Rust: the star arm (constructive
// digit search) on 200000 random cases from the LCG,
// n in 1..1000000000 (the full constraint range).

fn smallest_fair(len: i64) -> i64 {
    let half = len / 2;
    let mut value = 1;
    for _ in 0..half {
        value *= 10;
    }
    for _ in 0..(half - 1) {
        value = value * 10 + 1;
    }
    value
}

fn build(digits: &[i64], pos: i64, tight: bool, odds: i64, evens: i64, value: i64) -> Option<i64> {
    let len = digits.len() as i64;
    let half = len / 2;
    if odds > half || evens > half {
        return None;
    }
    if pos == len {
        return if odds == evens { Some(value) } else { None };
    }
    let start = if tight { digits[pos as usize] } else { 0 };
    for d in start..10 {
        if pos == 0 && d == 0 {
            continue;
        }
        let found = build(
            digits,
            pos + 1,
            tight && d == digits[pos as usize],
            odds + d % 2,
            evens + (1 - d % 2),
            value * 10 + d,
        );
        if let Some(v) = found {
            return Some(v);
        }
    }
    None
}

fn closest_fair(n: i64) -> i64 {
    let mut digits: Vec<i64> = Vec::new();
    let mut t = n;
    while t > 0 {
        digits.push(t % 10);
        t /= 10;
    }
    digits.reverse();
    let len = digits.len() as i64;
    if len % 2 == 1 {
        return smallest_fair(len + 1);
    }
    match build(&digits, 0, true, 0, 0, 0) {
        Some(v) => v,
        None => smallest_fair(len + 2),
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2417;
    let mut check: i64 = 0;
    for _ in 0..200000 {
        let n = 1 + next_random(&mut seed) % 1000000000;
        let got = closest_fair(n);
        check = (check * 131 + got) % 1000000007;
    }
    println!("200000 random cases: checksum {}", check);
}
