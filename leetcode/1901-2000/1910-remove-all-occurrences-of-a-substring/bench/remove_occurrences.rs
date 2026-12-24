// LeetCode #1910 bench -- Rust: the star arm (stack of chars, suffix
// compare and truncate) on 200 rounds of 20000 chars over the
// alphabet abc from the LCG, part "abc".
fn remove_occurrences(s: &str, part: &str) -> String {
    let p: Vec<char> = part.chars().collect();
    let mut stack: Vec<char> = Vec::new();
    for c in s.chars() {
        stack.push(c);
        if stack.len() >= p.len() && stack[stack.len() - p.len()..] == p[..] {
            stack.truncate(stack.len() - p.len());
        }
    }
    stack.into_iter().collect()
}

fn main() {
    let mut seed: i64 = 1910;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut s = String::new();
        for _ in 0..20000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            s.push((b'a' + ((seed / 65536) % 3) as u8) as char);
        }
        let got = remove_occurrences(&s, "abc");
        check = (check * 131 + got.len() as i64) % 1000000007;
        for c in got.chars() {
            check = (check * 131 + c as i64) % 1000000007;
        }
    }
    println!("200 rounds of 20000 chars: checksum {}", check);
}
