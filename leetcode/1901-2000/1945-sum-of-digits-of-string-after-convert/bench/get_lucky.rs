fn get_lucky(s: &str, k: i64) -> i64 {
    let mut sum = 0;
    for b in s.bytes() {
        let p = (b - b'a' + 1) as i64;
        sum += p / 10 + p % 10;
    }
    for _ in 1..k {
        let mut next = 0;
        while sum > 0 {
            next += sum % 10;
            sum /= 10;
        }
        sum = next;
    }
    sum
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1945;
    let mut words: Vec<String> = Vec::new();
    for _ in 0..10 {
        let mut s = String::new();
        for _ in 0..100 {
            s.push((b'a' + (next_random(&mut seed) % 26) as u8) as char);
        }
        words.push(s);
    }
    let mut check: i64 = 0;
    for _ in 0..1000000 {
        check = (check * 31 + get_lucky(&words[(check % 10) as usize], 1 + check % 10) + 1) % 1000000007;
    }
    println!("1000000 calls: checksum {}", check);
}
