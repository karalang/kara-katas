// LeetCode #3271 -- the bench, in Rust, the same as hash.kara: over the
// bytes, block by block, each block's letters summed by their place in
// the alphabet, mod 26, and that place's letter appended.

fn string_hash(s: &str, k: usize) -> String {
    let bytes = s.as_bytes();
    let mut result = String::new();
    let mut start = 0;
    while start < bytes.len() {
        let mut sum: i64 = 0;
        for i in start..start + k {
            sum += (bytes[i] - b'a') as i64;
        }
        result.push((b'a' + (sum % 26) as u8) as char);
        start += k;
    }
    result
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold(text: &str) -> i64 {
    text.chars().fold(0, |h, c| (h * 31 + c as i64) % 1000000007)
}

fn main() {
    // 200 random strings of 1000 letters, the constraints' most, each
    // hashed with every block length that divides 1000, 16 rounds, all
    // drawn before any is answered
    let mut seed = 3271;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..200 {
        strings.push((0..1000).map(|_| (b'a' + (next_random(&mut seed) % 26) as u8) as char).collect());
    }
    let divisors: Vec<usize> = (1..1001).filter(|k| 1000 % k == 0).collect();
    let mut total = 0usize;
    let mut check = 0i64;
    for _ in 0..16 {
        for s in &strings {
            for &k in &divisors {
                let h = string_hash(s, k);
                total += h.len();
                check = (check * 31 + fold(&h)) % 1000000007;
            }
        }
    }
    println!("200 strings of 1000 letters, 16 block lengths, 16 rounds: hash length sum {}, checksum {}", total, check);
}
