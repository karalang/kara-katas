// LeetCode #1957 bench: ten strings of 10^5 letters built once, five of
// all 26 letters in runs of 1 to 6 and five of two letters at random, then
// 1000 calls of the ★ arm, each on the string the checksum so far picks,
// its answer folded by its length and its middle letter.

fn make_fancy_string(s: &str) -> String {
    // a character is kept unless the last two kept are both the same as it
    let mut out = String::new();
    let mut last = ' ';
    let mut run = 0;
    for c in s.chars() {
        if c == last {
            run += 1;
        } else {
            last = c;
            run = 1;
        }
        if run <= 2 {
            out.push(c);
        }
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1957;
    let mut strings: Vec<String> = Vec::new();
    for k in 0..10 {
        let mut s = String::new();
        while s.len() < 100000 {
            if k % 2 == 0 {
                let c = (b'a' + (next_random(&mut seed) % 26) as u8) as char;
                let run = 1 + next_random(&mut seed) % 6;
                for _ in 0..run {
                    if s.len() < 100000 {
                        s.push(c);
                    }
                }
            } else {
                s.push((b'a' + (next_random(&mut seed) % 2) as u8) as char);
            }
        }
        strings.push(s);
    }
    let mut check: i64 = 0;
    for _ in 0..1000 {
        let out = make_fancy_string(&strings[(check % 10) as usize]);
        let mid = out.as_bytes()[out.len() / 2] as i64;
        check = (check * 31 + out.len() as i64 * 131 + mid) % 1000000007;
    }
    println!("1000 calls: checksum {}", check);
}
