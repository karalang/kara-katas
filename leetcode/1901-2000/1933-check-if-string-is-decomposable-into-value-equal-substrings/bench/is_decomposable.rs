// LeetCode #1933 bench -- Rust: the star arm (run-length index scan)
// on 200 rounds of run-structured strings of at least 50000 chars
// from the LCG. Each round's first run is 2 mod 3 (length 2, 5 or 8)
// when a drawn flag is set and 0 mod 3 (3, 6 or 9) otherwise, and
// every later run is 0 mod 3, with digits cycling 0..9 so runs never
// merge -- so the answer is exactly the flag, and the checksum
// varies from round to round.
fn is_decomposable(s: &[u8]) -> bool {
    let n = s.len();
    let mut twos: i64 = 0;
    let mut bad: i64 = 0;
    let mut i = 0usize;
    while i < n {
        let mut j = i + 1;
        while j < n && s[j] == s[i] {
            j += 1;
        }
        let run = (j - i) as i64;
        if run % 3 == 1 {
            bad = 1;
        }
        if run % 3 == 2 {
            twos += 1;
        }
        i = j;
    }
    bad == 0 && twos == 1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn bench_string(seed: &mut i64) -> Vec<u8> {
    let flag = next_random(seed) % 2;
    let first: [i64; 3] = if flag == 1 { [2, 5, 8] } else { [3, 6, 9] };
    let rest: [i64; 3] = [3, 6, 9];
    let mut s: Vec<u8> = Vec::new();
    let mut digit: i64 = 0;
    let run = first[(next_random(seed) % 3) as usize];
    for _ in 0..run {
        s.push(b'0' + digit as u8);
    }
    digit = (digit + 1) % 10;
    while s.len() < 50000 {
        let run = rest[(next_random(seed) % 3) as usize];
        for _ in 0..run {
            s.push(b'0' + digit as u8);
        }
        digit = (digit + 1) % 10;
    }
    s
}

fn main() {
    let mut seed: i64 = 1933;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let s = bench_string(&mut seed);
        let got = if is_decomposable(&s) { 1 } else { 0 };
        check = (check * 131 + got) % 1000000007;
    }
    println!("200 rounds of 50000-char strings: checksum {}", check);
}
