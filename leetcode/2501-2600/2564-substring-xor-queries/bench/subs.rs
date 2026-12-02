// LeetCode #2564 bench, Rust: the ★ arm (every value of up to 30 bits
// mapped to its first shortest place, then each query looked up) over 20
// strings of 5000 bits, 10 passes.
use std::collections::HashMap;

fn substring_xor_queries(s: &str, queries: &[[i64; 2]]) -> Vec<[i64; 2]> {
    let bits = s.as_bytes();
    let n = bits.len();
    let mut first: HashMap<i64, (i64, i64)> = HashMap::new();
    for i in 0..n {
        if bits[i] == b'0' {
            first.entry(0).or_insert((i as i64, i as i64));
            continue;
        }
        let mut value = 0i64;
        for j in i..n.min(i + 30) {
            value = value * 2 + (bits[j] - b'0') as i64;
            first.entry(value).or_insert((i as i64, j as i64));
        }
    }
    queries
        .iter()
        .map(|q| match first.get(&(q[0] ^ q[1])) {
            Some(&(l, r)) => [l, r],
            None => [-1, -1],
        })
        .collect()
}

struct Rng(i64);

impl Rng {
    fn next_random(&mut self) -> i64 {
        self.0 = (self.0 * 1103515245 + 12345) % 2147483648;
        self.0 / 65536
    }

    fn wide_random(&mut self) -> i64 {
        let hi = self.next_random();
        hi * 32768 + self.next_random()
    }
}

fn main() {
    let mut rng = Rng(2564);
    let mut strings: Vec<Vec<u8>> = (0..20).map(|_| (0..5000).map(|_| if rng.next_random() % 2 == 0 { b'1' } else { b'0' }).collect()).collect();
    let n = strings.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..10 {
        for bits in strings.iter_mut() {
            let at = (rng.next_random() % 5000) as usize;
            bits[at] = if bits[at] == b'0' { b'1' } else { b'0' };
        }
        let start = check % n;
        for i in 0..n {
            let qs: Vec<[i64; 2]> = (0..100)
                .map(|_| {
                    let a = rng.wide_random() % 1048576;
                    [a, rng.wide_random() % 1048576]
                })
                .collect();
            let s = String::from_utf8(strings[((start + i) % n) as usize].clone()).unwrap();
            for p in substring_xor_queries(&s, &qs) {
                check = (check * 31 + (p[0] + 1) * 7 + p[1] + 1 + pass) % 1000000007;
            }
        }
    }
    println!("10 passes over 20 strings of 5000 bits: checksum {check}");
}
