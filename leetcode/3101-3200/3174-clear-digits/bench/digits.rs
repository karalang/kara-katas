// Mirror of digits.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn clear_digits(s: String) -> String {
    let mut kept = String::new();
    for c in s.chars() {
        if c.is_ascii_digit() {
            kept.pop();
        } else {
            kept.push(c);
        }
    }
    kept
}

fn main() {
    let mut seed: i64 = 3174;
    let mut strings: Vec<String> = Vec::new();
    for t in 0..30000 {
        let letters = 1 + t % 26;
        let digits = t % 50;
        let mut s = String::new();
        let mut open = 0;
        for _ in 0..100 {
            if open > 0 && next_random(&mut seed) % 100 < digits {
                s.push((b'0' + (next_random(&mut seed) % 10) as u8) as char);
                open -= 1;
            } else {
                s.push((b'a' + (next_random(&mut seed) % letters) as u8) as char);
                open += 1;
            }
        }
        strings.push(s);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..12 {
        for s in strings.iter() {
            let left = clear_digits(s.clone());
            total += left.len() as i64;
            for &b in left.as_bytes() {
                check = (check * 31 + b as i64) % 1000000007;
            }
        }
    }
    println!("30000 strings of 100 characters, 12 rounds: {} characters, checksum {}", total, check);
}
