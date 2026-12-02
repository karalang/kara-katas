// LeetCode #1876: Substrings of Size Three with Distinct Characters -- the
// bench in Rust: the same ★ algorithm and workload as
// count_good_substrings.kara.

fn count_good_substrings(s: &str) -> i64 {
    let c: Vec<char> = s.chars().collect();
    let mut good = 0;
    for w in c.windows(3) {
        if w[0] != w[1] && w[1] != w[2] && w[0] != w[2] {
            good += 1;
        }
    }
    good
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1876;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..1000 {
        let letters = 2 + next_random(&mut seed) % 25;
        let mut s = String::new();
        for _ in 0..100 {
            s.push((b'a' + (next_random(&mut seed) % letters) as u8) as char);
        }
        strings.push(s);
    }
    let mut check: i64 = 0;
    for call in 0..1000000i64 {
        let good = count_good_substrings(&strings[((check * 7 + call) % 1000) as usize]);
        check = (check * 31 + good + 1) % 1000000007;
    }
    println!("1000000 calls: checksum {check}");
}
