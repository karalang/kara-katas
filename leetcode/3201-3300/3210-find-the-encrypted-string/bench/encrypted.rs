// Mirror of encrypted.kara (the ★ arm) and its bench.

fn get_encrypted_string(s: &str, k: i64) -> String {
    let chars: Vec<char> = s.chars().collect();
    let n = chars.len();
    let k = k as usize;
    (0..n).map(|i| chars[(i + k) % n]).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3210;
    let alphabet: Vec<char> = "abcdefghijklmnopqrstuvwxyz".chars().collect();
    let mut strings: Vec<String> = Vec::new();
    let mut ks: Vec<i64> = Vec::new();
    for _ in 0..1000 {
        let s: String = (0..100).map(|_| alphabet[(next_random(&mut seed) % 26) as usize]).collect();
        strings.push(s);
        ks.push(1 + next_random(&mut seed) % 10000);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..500 {
        for (t, s) in strings.iter().enumerate() {
            let out = get_encrypted_string(s, ks[t]);
            let d = out.as_bytes()[t % 100] as i64;
            total += d;
            check = (check * 31 + d) % 1000000007;
        }
    }
    println!("1000 strings of 100 letters, 500 rounds: letter sum {}, checksum {}", total, check);
}
