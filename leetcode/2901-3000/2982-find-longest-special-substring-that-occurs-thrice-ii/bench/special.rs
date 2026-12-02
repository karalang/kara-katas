// LeetCode #2982: Find Longest Special Substring That Occurs Thrice II --
// the bench twin of special.kara: each letter's three longest runs
// a >= b >= c give max(a - 2, min(a - 1, b), c).

fn maximum_length(s: &String) -> i64 {
    let mut top: Vec<Vec<i64>> = vec![vec![0, 0, 0]; 26];
    let b = s.as_bytes();
    let mut i = 0;
    while i < b.len() {
        let mut j = i;
        while j < b.len() && b[j] == b[i] {
            j += 1;
        }
        let c = (b[i] - b'a') as usize;
        let mut run = (j - i) as i64;
        for k in 0..3 {
            if run > top[c][k] {
                let was = top[c][k];
                top[c][k] = run;
                run = was;
            }
        }
        i = j;
    }
    let mut best = 0;
    for runs in &top {
        let (a, b, c) = (runs[0], runs[1], runs[2]);
        best = best.max(a - 2).max(b.min(a - 1)).max(c);
    }
    if best > 0 { best } else { -1 }
}

static mut SEED: i64 = 2982;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (20, 5i64);
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let mut s = String::new();
        let mut c = 0;
        for i in 0..500000 {
            if i == 0 || next_random() % 10 >= 9 {
                c = next_random() % 3;
            }
            s.push((b'a' + c as u8) as char);
        }
        cases.push(s);
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for s in &cases {
            check = (check * 31 + maximum_length(s) + 1 + round) % 1000000007;
        }
    }
    println!("{} strings of 500000 letters, {} rounds: checksum {}", count, rounds, check);
}
