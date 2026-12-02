// Mirror of compress.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn compressed_string(word: String) -> String {
    let letters = word.as_bytes();
    let n = letters.len();
    let mut comp = String::new();
    let mut i = 0;
    while i < n {
        let c = letters[i];
        let mut run = 1;
        while run < 9 && i + run < n && letters[i + run] == c {
            run += 1;
        }
        comp.push((b'0' + run as u8) as char);
        comp.push(c as char);
        i += run;
    }
    comp
}

fn main() {
    let mut seed: i64 = 3163;
    let mut words: Vec<String> = Vec::new();
    for w in 0..24i64 {
        let letters = 1 + (w * 5) % 26;
        let stay = (w * 37) % 96;
        let mut word = String::new();
        let mut c = 0;
        for _ in 0..200000 {
            if next_random(&mut seed) % 100 >= stay {
                c = next_random(&mut seed) % letters;
            }
            word.push((b'a' + c as u8) as char);
        }
        words.push(word);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..3 {
        for word in words.iter() {
            let comp = compressed_string(word.clone());
            let bytes = comp.as_bytes();
            let n = bytes.len();
            total += n as i64;
            check = (check * 31 + n as i64 + bytes[0] as i64 + bytes[n / 2] as i64 + bytes[n - 1] as i64) % 1000000007;
        }
    }
    println!("24 words of 200000 letters, 3 rounds: {} characters, checksum {}", total, check);
}
