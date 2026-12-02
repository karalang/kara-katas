fn are_occurrences_equal(s: &str) -> bool {
    let mut counts = [0i64; 26];
    for b in s.bytes() {
        counts[(b - b'a') as usize] += 1;
    }
    let mut seen = 0;
    for &c in counts.iter() {
        if c == 0 {
            continue;
        }
        if seen != 0 && c != seen {
            return false;
        }
        seen = c;
    }
    true
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 1941;
    let mut strings: Vec<String> = Vec::new();
    for i in 0..5 {
        let k = 2 + 5 * i;
        let mut chars: Vec<u8> = Vec::new();
        for _ in 0..1000 / k {
            for c in 0..k {
                chars.push(b'a' + c as u8);
            }
        }
        for j in (1..chars.len()).rev() {
            let r = (next_random(&mut seed) % (j as i64 + 1)) as usize;
            chars.swap(j, r);
        }
        strings.push(String::from_utf8(chars.clone()).unwrap());
        chars[0] = if chars[0] == b'a' { b'b' } else { b'a' };
        strings.push(String::from_utf8(chars).unwrap());
    }
    let mut check: i64 = 0;
    for _ in 0..100000 {
        let got = are_occurrences_equal(&strings[(check % 10) as usize]);
        check = (check * 31 + if got { 2 } else { 1 }) % 1000000007;
    }
    println!("100000 calls: checksum {}", check);
}
