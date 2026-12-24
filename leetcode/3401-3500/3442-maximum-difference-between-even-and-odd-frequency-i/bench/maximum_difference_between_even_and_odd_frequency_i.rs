// LeetCode #3442 bench -- Rust: the star arm (fixed
// frequency table plus iterator max/min probes) on
// 200000 random strings
// from the LCG, built from per-letter counts over the
// first k letters (k in 2..8): 'a' odd 1..9, 'b' even
// 2..10, later letters 0..9 -- the harness generation
// scaled up, so both parities are always present. The
// checksum folds in each answer (which can be
// negative) as ((check * 131 + got) % 1000000007 +
// 1000000007) % 1000000007.

fn max_difference(s: &str) -> i64 {
    let mut freq = [0i64; 26];
    for &b in s.as_bytes() {
        freq[(b - b'a') as usize] += 1;
    }
    let max_odd = freq.iter().filter(|f| *f % 2 == 1).max();
    let min_even = freq.iter().filter(|f| **f > 0 && *f % 2 == 0).min();
    match (max_odd, min_even) {
        (Some(odd), Some(even)) => odd - even,
        _ => 0,
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3442;
    let mut check: i64 = 0;
    for _ in 0..200000 {
        let k = 2 + next_random(&mut seed) % 7;
        let mut bytes: Vec<u8> = Vec::new();
        for i in 0..k {
            let r = next_random(&mut seed);
            let count = if i == 0 {
                1 + 2 * (r % 5)
            } else if i == 1 {
                2 + 2 * (r % 5)
            } else {
                r % 10
            };
            for _ in 0..count {
                bytes.push(b'a' + i as u8);
            }
        }
        let s = String::from_utf8(bytes).unwrap();
        let got = max_difference(&s);
        check = ((check * 131 + got) % 1000000007 + 1000000007) % 1000000007;
    }
    println!("200000 random cases: checksum {}", check);
}
