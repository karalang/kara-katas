// LeetCode #2546 bench, Rust: the ★ arm (possible exactly when both
// strings hold a 1 or neither does) over 1000 pairs of 1000-character
// strings, 1000 passes.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn sparse(seed: &mut i64) -> String {
    let one = if next_random(seed) % 4 == 0 { -1 } else { next_random(seed) % 1000 };
    (0..1000).map(|i| if i == one { '1' } else { '0' }).collect()
}

fn make_strings_equal(s: &str, target: &str) -> bool {
    s.contains('1') == target.contains('1')
}

fn main() {
    let mut seed: i64 = 2546;
    let mut pairs: Vec<(String, String)> = Vec::new();
    for _ in 0..1000 {
        let s = sparse(&mut seed);
        let target = sparse(&mut seed);
        pairs.push((s, target));
    }
    let n = pairs.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..1000 {
        let start = check % n;
        for i in 0..n {
            let (s, target) = &pairs[((start + i) % n) as usize];
            let a = if make_strings_equal(s, target) { 1 } else { 0 };
            check = (check * 31 + a + 100 + pass) % 1000000007;
        }
    }
    println!("1000 passes over 1000 pairs: checksum {check}");
}
