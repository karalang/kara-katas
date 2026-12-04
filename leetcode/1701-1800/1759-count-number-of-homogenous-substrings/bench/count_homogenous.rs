// LeetCode #1759: Count Number of Homogenous Substrings -- the bench in
// Rust, mirroring count_homogenous.kara: one pass keeping the length of
// the run so far.
const MOD: i64 = 1000000007;

fn count_homogenous(s: &str) -> i32 {
    let bytes = s.as_bytes();
    let mut count: i64 = 0;
    let mut run: i64 = 0;
    for i in 0..bytes.len() {
        run = if i > 0 && bytes[i] == bytes[i - 1] { run + 1 } else { 1 };
        count = (count + run) % MOD;
    }
    count as i32
}

fn main() {
    let mut seed: i64 = 1759;
    let mut strings: Vec<String> = Vec::new();
    for _ in 0..1000 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        let n = 1 + (seed / 65536 * 32768 + seed / 65536) % 100000;
        seed = (seed * 1103515245 + 12345) % 2147483648;
        let stay = seed / 65536 % 101;
        let mut s = String::new();
        let mut last = 'a';
        for i in 0..n {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            if i == 0 || seed / 65536 % 100 >= stay {
                seed = (seed * 1103515245 + 12345) % 2147483648;
                last = char::from_u32(97 + (seed / 65536 % 26) as u32).unwrap();
            }
            s.push(last);
        }
        strings.push(s);
    }
    let mut check: i64 = 0;
    for call in 0..6000i64 {
        let s = &strings[((check + call * 7919) % 1000) as usize];
        check = (check * 31 + count_homogenous(s) as i64) % 1000000007;
    }
    println!("6000 calls over 1000 strings: checksum {}", check);
}
