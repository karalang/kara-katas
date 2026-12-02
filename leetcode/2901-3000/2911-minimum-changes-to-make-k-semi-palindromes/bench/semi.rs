// LeetCode #2911: Minimum Changes to Make K Semi-palindromes -- the
// bench's Rust mirror (see semi.kara).

const NONE: i64 = 1000000000;

fn minimum_changes(s: &str, k: usize) -> i64 {
    let b = s.as_bytes();
    let n = b.len();
    let mut cost = vec![vec![NONE; n + 1]; n + 1];
    for i in 0..n {
        for j in i + 2..n + 1 {
            let len = j - i;
            for d in 1..len {
                if len % d != 0 {
                    continue;
                }
                let mut changes = 0;
                for r in 0..d {
                    let mut lo = i + r;
                    let mut hi = j - d + r;
                    while lo < hi {
                        if b[lo] != b[hi] {
                            changes += 1;
                        }
                        lo += d;
                        hi -= d;
                    }
                }
                cost[i][j] = cost[i][j].min(changes);
            }
        }
    }
    let mut best = vec![vec![NONE; k + 1]; n + 1];
    best[0][0] = 0;
    for j in 2..n + 1 {
        for p in 1..k + 1 {
            for i in 2 * (p - 1)..j - 1 {
                if best[i][p - 1] < NONE {
                    best[j][p] = best[j][p].min(best[i][p - 1] + cost[i][j]);
                }
            }
        }
    }
    best[n][k]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, rounds, n) = (30, 2i64, 200i64);
    let mut seed = 2911i64;
    let mut cases: Vec<(String, usize)> = Vec::new();
    for _ in 0..count {
        let letters = 1 + next_random(&mut seed) % 26;
        let s: String = (0..n).map(|_| (97 + next_random(&mut seed) % letters) as u8 as char).collect();
        let k = 1 + next_random(&mut seed) % (n / 2);
        cases.push((s, k as usize));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for round in 0..rounds {
        for (s, k) in cases.iter() {
            let changes = minimum_changes(s, *k);
            total += changes;
            check = (check * 31 + changes + round) % 1000000007;
        }
    }
    println!("{count} strings of {n}, {rounds} rounds: changes total {total}, checksum {check}");
}
