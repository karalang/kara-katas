// LeetCode #3438 bench -- Rust: the star arm (frequency
// table plus windows(2) scan) on 200000 random strings
// from the LCG: 2..20 digits over '1'..='m' with m in
// 1..5, the harness generation scaled up, so valid pairs
// occur often and the scan often stops early. The
// checksum folds in each answer as its two-digit value,
// or 0 for the empty answer.

fn find_valid_pair(s: &str) -> String {
    let bytes = s.as_bytes();
    let mut freq = [0i64; 10];
    for &b in bytes {
        freq[(b - b'0') as usize] += 1;
    }
    match bytes.windows(2).find(|pair| {
        let a = (pair[0] - b'0') as i64;
        let b = (pair[1] - b'0') as i64;
        a != b && freq[a as usize] == a && freq[b as usize] == b
    }) {
        Some(pair) => String::from_utf8(pair.to_vec()).unwrap(),
        None => String::new(),
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3438;
    let mut check: i64 = 0;
    for _ in 0..200000 {
        let n = (2 + next_random(&mut seed) % 19) as usize;
        let m = 1 + next_random(&mut seed) % 5;
        let bytes: Vec<u8> = (0..n)
            .map(|_| b'1' + (next_random(&mut seed) % m) as u8)
            .collect();
        let s = String::from_utf8(bytes).unwrap();
        let ans = find_valid_pair(&s);
        let got = if ans.is_empty() {
            0
        } else {
            (ans.as_bytes()[0] - b'0') as i64 * 10 + (ans.as_bytes()[1] - b'0') as i64
        };
        check = (check * 131 + got) % 1000000007;
    }
    println!("200000 random cases: checksum {}", check);
}
