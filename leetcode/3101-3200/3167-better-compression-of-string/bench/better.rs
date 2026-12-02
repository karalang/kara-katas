// Mirror of better.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn better_compression(compressed: String) -> String {
    let mut tally = [0i64; 26];
    let mut letter = 0;
    let mut count = 0;
    for &b in compressed.as_bytes() {
        if b >= b'a' && b <= b'z' {
            tally[letter] += count;
            letter = (b - b'a') as usize;
            count = 0;
        } else {
            count = count * 10 + (b - b'0') as i64;
        }
    }
    tally[letter] += count;
    let mut better = String::new();
    for i in 0..26 {
        if tally[i] > 0 {
            better.push((b'a' + i as u8) as char);
            better.push_str(&tally[i].to_string());
        }
    }
    better
}

fn main() {
    let mut seed: i64 = 3167;
    let mut texts: Vec<String> = Vec::new();
    for t in 0..40 {
        let letters = 1 + (t * 7) % 26;
        let mut text = String::new();
        loop {
            let letter = (b'a' + (next_random(&mut seed) % letters) as u8) as char;
            let count = 1 + next_random(&mut seed) % 10000;
            let piece = format!("{}{}", letter, count);
            if text.len() + piece.len() > 60000 {
                break;
            }
            text.push_str(&piece);
        }
        texts.push(text);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..20 {
        for text in texts.iter() {
            let better = better_compression(text.clone());
            total += better.len() as i64;
            for &b in better.as_bytes() {
                check = (check * 31 + b as i64) % 1000000007;
            }
        }
    }
    println!("40 texts of 60000 characters, 20 rounds: {} characters, checksum {}", total, check);
}
