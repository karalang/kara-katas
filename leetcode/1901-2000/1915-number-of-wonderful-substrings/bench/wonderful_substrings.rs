// LeetCode #1915: Number of Wonderful Substrings --
// the bench in Rust: the ★ arm over 300 calls, as wonderful_substrings.kara.

fn wonderful_substrings(word: &str) -> i64 {
    let mut seen = vec![0i64; 1024];
    seen[0] = 1;
    let mut mask = 0usize;
    let mut total = 0i64;
    for b in word.bytes() {
        mask ^= 1 << (b - b'a');
        total += seen[mask];
        for bit in 0..10 {
            total += seen[mask ^ (1 << bit)];
        }
        seen[mask] += 1;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1915;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..20 {
        let mut s = String::new();
        for _ in 0..100000 {
            s.push((b'a' + (next_random(&mut seed) % 10) as u8) as char);
        }
        words.push(s);
    }
    let mut check: i64 = 0;
    for i in 0..300i64 {
        let count = wonderful_substrings(&words[((check + i) % 20) as usize]);
        check = (check * 31 + count) % 1000000007;
    }
    println!("300 calls: checksum {}", check);
}
