// LeetCode #1888: Minimum Number of Flips to Make the Binary String
// Alternating -- the bench in Rust: the same ★ algorithm and workload as
// min_flips.kara.

fn min_flips(s: &str) -> i64 {
    let n = s.len();
    let bytes = s.as_bytes();
    let mut best = n as i64;
    let mut diff: i64 = 0;
    for i in 0..2 * n {
        let b = (bytes[i % n] - b'0') as usize;
        if b != i % 2 {
            diff += 1;
        }
        if i >= n {
            let o = (bytes[(i - n) % n] - b'0') as usize;
            if o != (i - n) % 2 {
                diff -= 1;
            }
        }
        if i >= n - 1 {
            best = best.min(diff).min(n as i64 - diff);
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1888i64;
    let mut cases: Vec<String> = Vec::new();
    for c in 0..20 {
        let n = 100000 - c % 2;
        let mut s = String::with_capacity(n);
        for _ in 0..n {
            s.push(if next_random(&mut seed) % 2 == 0 { '0' } else { '1' });
        }
        cases.push(s);
    }
    let mut check: i64 = 0;
    for call in 0..200i64 {
        let s = &cases[((check * 7 + call) % 20) as usize];
        check = (check * 31 + min_flips(s)) % 1000000007;
    }
    println!("200 calls: checksum {}", check);
}
