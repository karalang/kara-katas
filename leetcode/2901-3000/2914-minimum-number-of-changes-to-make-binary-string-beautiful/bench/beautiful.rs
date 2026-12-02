// LeetCode #2914: Minimum Number of Changes to Make Binary String
// Beautiful -- the bench's Rust mirror (see beautiful.kara).

fn min_changes(s: &str) -> i64 {
    let b = s.as_bytes();
    let mut changes = 0;
    let mut i = 0;
    while i < b.len() {
        if b[i] != b[i + 1] {
            changes += 1;
        }
        i += 2;
    }
    changes
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (400, 10i64, 100000);
    let mut seed = 2914i64;
    let mut cases: Vec<String> = Vec::new();
    for _ in 0..count {
        let mean = 1 + next_random(&mut seed) % 20;
        let mut bit = next_random(&mut seed) % 2;
        let mut s = String::with_capacity(n);
        for _ in 0..n {
            if next_random(&mut seed) % mean == 0 {
                bit = 1 - bit;
            }
            s.push(if bit == 0 { '0' } else { '1' });
        }
        cases.push(s);
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for s in cases.iter() {
            let changes = min_changes(s);
            total += changes;
            check = (check * 31 + changes + round) % 1000000007;
        }
    }
    println!("{count} strings of {n}, {rounds} rounds: changes total {total}, checksum {check}");
}
