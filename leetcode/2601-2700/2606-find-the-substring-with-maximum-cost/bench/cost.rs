// LeetCode #2606: Find the Substring With Maximum Cost -- the ★ arm in
// Rust, benched: the same table and walk, and the same workload as
// cost.kara.

fn maximum_cost_substring(s: &str, chars: &str, vals: &[i64]) -> i64 {
    let mut value: Vec<i64> = (1..27).collect();
    for (i, c) in chars.chars().enumerate() {
        value[(c as u8 - b'a') as usize] = vals[i];
    }
    let mut best = 0;
    let mut here = 0;
    for c in s.chars() {
        here = (here + value[(c as u8 - b'a') as usize]).max(0);
        best = best.max(here);
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2606i64;
    let mut s = String::new();
    for _ in 0..100000 {
        s.push((b'a' + (next_random(&mut seed) % 26) as u8) as char);
    }
    let mut check = 0i64;
    for pass in 0..2000i64 {
        let mut chars = String::new();
        let mut vals: Vec<i64> = Vec::new();
        for i in 0..26u8 {
            if next_random(&mut seed) % 4 == 0 {
                chars.push((b'a' + i) as char);
                vals.push(next_random(&mut seed) % 2001 - 1000);
            }
        }
        check = (check * 31 + maximum_cost_substring(&s, &chars, &vals) + pass) % 1000000007;
    }
    println!("2000 passes over 100000 letters: checksum {}", check);
}
