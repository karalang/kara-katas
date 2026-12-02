// LeetCode #3106 bench -- the ★ arm's mirror: greedy from the left, each
// letter to 'a' when the budget covers its cyclic distance, else pulled
// down by the whole budget.

fn get_smallest_string(s: &str, k: i64) -> String {
    let mut left = k;
    let mut out = String::with_capacity(s.len());
    for b in s.bytes() {
        let up = (b - b'a') as i64;
        let to_a = up.min(26 - up);
        if to_a <= left {
            left -= to_a;
            out.push('a');
        } else {
            out.push((b - left as u8) as char);
            left = 0;
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn digest(t: &str) -> i64 {
    t.bytes().fold(0, |h, b| (h * 131 + b as i64) % 1000000007)
}

fn main() {
    let (count, size) = (12, 400000);
    let mut seed = 3106;
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let mut s = String::with_capacity(size);
        for _ in 0..size {
            s.push((b'a' + (next_random(&mut seed) % 26) as u8) as char);
        }
        cases.push(s);
    }
    let mut check = 0;
    for (r, s) in cases.iter().enumerate() {
        // five budgets, 260000 apart, from 20000 r
        for j in 0..5 {
            let k = 20000 * r as i64 + 260000 * j;
            check = (check * 31 + digest(&get_smallest_string(s, k))) % 1000000007;
        }
    }
    println!("{} strings of {} letters, 5 budgets each: checksum {}", count, size, check);
}
