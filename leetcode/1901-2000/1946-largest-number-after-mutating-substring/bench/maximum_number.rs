// LeetCode #1946 bench: ten strings of 10^5 random digits and ten random
// `change` lists built once, then 300 calls of the ★ arm, each on the
// string and list the checksum so far picks, its answer folded in.

fn maximum_number(num: &str, change: &[i64]) -> String {
    // one pass: the substring opens at the first digit `change` raises and
    // closes for good at the first one after it that `change` lowers
    let mut out = String::with_capacity(num.len());
    let mut opened = false;
    let mut closed = false;
    for c in num.chars() {
        let d = c as i64 - '0' as i64;
        let to = change[d as usize];
        if !opened && to > d {
            opened = true;
        } else if opened && to < d {
            closed = true;
        }
        if opened && !closed {
            out.push((b'0' + to as u8) as char);
        } else {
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
    let mut seed = 1946;
    let mut nums: Vec<String> = Vec::new();
    let mut changes: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut s = String::new();
        for _ in 0..100000 {
            s.push((b'0' + (next_random(&mut seed) % 10) as u8) as char);
        }
        nums.push(s);
        changes.push((0..10).map(|_| next_random(&mut seed) % 10).collect());
    }
    let mut check: i64 = 0;
    for _ in 0..300 {
        let got = maximum_number(&nums[(check % 10) as usize], &changes[(check / 10 % 10) as usize]);
        for b in got.bytes() {
            check = (check * 31 + (b - b'0') as i64 + 1) % 1000000007;
        }
    }
    println!("300 calls: checksum {}", check);
}
