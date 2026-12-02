// LeetCode #1881: Maximum Value after Insertion -- the bench in Rust: the
// same ★ algorithm and workload as max_value.kara.

fn max_value(n: &str, x: i64) -> String {
    let b: Vec<u8> = n.bytes().collect();
    let digit = b'0' + x as u8;
    let negative = b[0] == b'-';
    let mut at = if negative { 1 } else { 0 };
    while at < b.len() {
        if (negative && b[at] > digit) || (!negative && b[at] < digit) {
            break;
        }
        at += 1;
    }
    let mut out: Vec<char> = n.chars().collect();
    out.insert(at, digit as char);
    out.iter().collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1881;
    let mut numbers: Vec<String> = Vec::new();
    for _ in 0..200 {
        let mut s = String::new();
        if next_random(&mut seed) % 2 == 0 {
            s.push('-');
        }
        s.push((b'1' + (next_random(&mut seed) % 9) as u8) as char);
        for _ in 1..10000 {
            s.push((b'0' + (next_random(&mut seed) % 10) as u8) as char);
        }
        numbers.push(s);
    }
    let mut check: i64 = 0;
    for call in 0..10000i64 {
        let n = &numbers[((check * 7 + call) % 200) as usize];
        let out = max_value(n, 1 + check % 9);
        let b = out.as_bytes();
        check = (check * 31 + out.len() as i64 + b[(check % out.len() as i64) as usize] as i64) % 1000000007;
    }
    println!("10000 calls: checksum {check}");
}
