// LeetCode #3114 bench -- the ★ arm: each '?' takes the largest digit
// that still leaves a valid time, left to right.

fn find_latest_time(s: &str) -> String {
    let mut t: Vec<char> = s.chars().collect();
    if t[0] == '?' {
        t[0] = if t[1] == '?' || t[1] <= '1' { '1' } else { '0' };
    }
    if t[1] == '?' {
        t[1] = if t[0] == '1' { '1' } else { '9' };
    }
    if t[3] == '?' {
        t[3] = '5';
    }
    if t[4] == '?' {
        t[4] = '9';
    }
    t.iter().collect()
}

fn minutes(time: &str) -> i64 {
    let d: Vec<i64> = time.chars().filter(|&c| c != ':').map(|c| c as i64 - '0' as i64).collect();
    (d[0] * 10 + d[1]) * 60 + d[2] * 10 + d[3]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 1500000;
    let mut seed = 3114;
    // a random valid time, each digit hidden behind '?' by a coin toss
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let total = next_random(&mut seed) % 720;
        let time = format!("{:02}:{:02}", total / 60, total % 60);
        let mut hidden = String::new();
        for c in time.chars() {
            hidden.push(if c != ':' && next_random(&mut seed) % 2 == 0 { '?' } else { c });
        }
        cases.push(hidden);
    }
    let mut check = 0;
    for s in &cases {
        check = (check * 31 + minutes(&find_latest_time(s))) % 1000000007;
    }
    println!("{} patterns: checksum {}", count, check);
}
