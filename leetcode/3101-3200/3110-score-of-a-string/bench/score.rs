// LeetCode #3110 bench -- the ★ arm: the bytes beside their own tail,
// each pair's absolute difference summed.

fn score_of_string(s: &str) -> i64 {
    let bytes = s.as_bytes();
    bytes.iter().zip(bytes.iter().skip(1)).map(|(&a, &b)| (a as i64 - b as i64).abs()).sum()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, n) = (12, 1000000);
    let mut seed = 3110;
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let mut s = String::new();
        for _ in 0..n {
            s.push((b'a' + (next_random(&mut seed) % 26) as u8) as char);
        }
        cases.push(s);
    }
    let mut check = 0;
    for s in &cases {
        check = (check * 31 + score_of_string(s)) % 1000000007;
    }
    println!("{} strings of {} letters: checksum {}", count, n, check);
}
