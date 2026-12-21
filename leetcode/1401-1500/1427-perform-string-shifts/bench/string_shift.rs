// LeetCode #1427 bench -- Rust: the star arm (net rotation by slicing)
// on 50 rounds of a 100000-char string with 100000 shifts, LCG-drawn.

fn string_shift(s: &str, shift: &[[i32; 2]]) -> String {
    let n = s.len() as i64;
    if n == 0 {
        return s.to_string();
    }
    let mut net: i64 = 0;
    for pair in shift {
        if pair[0] == 0 {
            net += pair[1] as i64;
        } else {
            net -= pair[1] as i64;
        }
    }
    let net = (((net % n) + n) % n) as usize;
    let mut out = String::with_capacity(s.len());
    out.push_str(&s[net..]);
    out.push_str(&s[..net]);
    out
}

fn main() {
    let alphabet = b"abcdefghijklmnopqrstuvwxyz";
    let mut seed: i64 = 1427;
    let mut check: i64 = 0;
    for _ in 0..50 {
        let mut bytes = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            bytes.push(alphabet[((seed / 65536) % 26) as usize]);
        }
        let s = String::from_utf8(bytes).unwrap();
        let mut shift = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let direction = ((seed / 65536) % 2) as i32;
            seed = (seed * 1103515245 + 12345) % 2147483648;
            let amount = ((seed / 65536) % 1000) as i32;
            shift.push([direction, amount]);
        }
        let got = string_shift(&s, &shift);
        let mut hash: i64 = 0;
        for c in got.chars() {
            hash = (hash * 131 + c as i64) % 1000000007;
        }
        check = (check * 131 + hash) % 1000000007;
    }
    println!("50 rounds of 100000 chars and 100000 shifts: checksum {}", check);
}
