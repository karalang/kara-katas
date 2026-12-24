// LeetCode #2330 bench -- Rust: the star arm (two pointers over
// the bytes, counting mismatched mirror pairs, stopping at the
// third) on 100000 random cases from the LCG: length 1..48 over
// `abcd`.

fn make_palindrome(s: &str) -> bool {
    let b = s.as_bytes();
    let mut bad = 0;
    let (mut i, mut j) = (0, b.len() as i64 - 1);
    while i < j {
        if b[i as usize] != b[j as usize] {
            bad += 1;
            if bad > 2 {
                return false;
            }
        }
        i += 1;
        j -= 1;
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let letters = b"abcd";
    let mut seed: i64 = 2330;
    let mut check: i64 = 0;
    for _ in 0..100000 {
        let n = 1 + next_random(&mut seed) % 48;
        let mut s = String::new();
        for _ in 0..n {
            s.push(letters[(next_random(&mut seed) % 4) as usize] as char);
        }
        let got = if make_palindrome(&s) { 1 } else { 0 };
        check = (check * 131 + got) % 1000000007;
    }
    println!("100000 random cases: checksum {}", check);
}
