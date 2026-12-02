// LeetCode #2977: Minimum Cost to Convert String II -- the bench twin of
// convert.kara: the rules' words numbered in a hash map, Floyd-Warshall
// between them, and a DP over the source's prefixes.
use std::collections::HashMap;

fn minimum_cost(source: &String, target: &String, original: &Vec<String>, changed: &Vec<String>, cost: &Vec<i64>) -> i64 {
    let far = i64::MAX / 4;
    let mut id: HashMap<String, usize> = HashMap::new();
    for w in original.iter().chain(changed.iter()) {
        if !id.contains_key(w) {
            let k = id.len();
            id.insert(w.clone(), k);
        }
    }
    let w = id.len();
    let mut dist: Vec<Vec<i64>> = vec![vec![far; w]; w];
    for x in 0..w {
        dist[x][x] = 0;
    }
    for i in 0..cost.len() {
        let x = id[&original[i]];
        let y = id[&changed[i]];
        dist[x][y] = dist[x][y].min(cost[i]);
    }
    for k in 0..w {
        for x in 0..w {
            for y in 0..w {
                if dist[x][k] + dist[k][y] < dist[x][y] {
                    dist[x][y] = dist[x][k] + dist[k][y];
                }
            }
        }
    }
    let mut lengths: Vec<usize> = original.iter().map(|s| s.len()).collect();
    lengths.sort();
    lengths.dedup();
    let n = source.len();
    let s = source.as_bytes();
    let t = target.as_bytes();
    let mut best: Vec<i64> = vec![far; n + 1];
    best[0] = 0;
    for i in 0..n {
        if best[i] == far {
            continue;
        }
        if s[i] == t[i] {
            best[i + 1] = best[i + 1].min(best[i]);
        }
        for &len in &lengths {
            if i + len > n {
                break;
            }
            if let (Some(&x), Some(&y)) = (id.get(&source[i..i + len]), id.get(&target[i..i + len])) {
                let step = dist[x][y];
                if step < far {
                    best[i + len] = best[i + len].min(best[i] + step);
                }
            }
        }
    }
    if best[n] == far { -1 } else { best[n] }
}

static mut SEED: i64 = 2977;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn word(len: i64, alphabet: i64) -> String {
    (0..len).map(|_| (b'a' + (next_random() % alphabet) as u8) as char).collect()
}

fn case(n: i64, alphabet: i64, rules: i64, wide: i64, top: i64) -> (String, String, Vec<String>, Vec<String>, Vec<i64>) {
    let mut original: Vec<String> = Vec::new();
    let mut changed: Vec<String> = Vec::new();
    let mut cost: Vec<i64> = Vec::new();
    while (original.len() as i64) < rules {
        let len = 1 + next_random() % wide;
        let x = word(len, alphabet);
        let y = word(len, alphabet);
        if x != y {
            original.push(x);
            changed.push(y);
            let hi = next_random() * 32768;
            cost.push(1 + (hi + next_random()) % top);
        }
    }
    let source = word(n, alphabet);
    let mut target = String::new();
    let mut at = 0;
    while at < n {
        let len = (1 + next_random() % wide).min(n - at);
        if next_random() % 2 == 0 {
            target.push_str(&source[at as usize..(at + len) as usize]);
        } else {
            target.push_str(&word(len, alphabet));
        }
        at += len;
    }
    (source, target, original, changed, cost)
}

fn main() {
    let (count, rounds) = (1000, 3i64);
    let cases: Vec<_> = (0..count).map(|_| case(1000, 2, 100, 4, 1000000)).collect();
    let mut check = 0i64;
    for round in 0..rounds {
        for (source, target, original, changed, cost) in &cases {
            check = (check * 31 + minimum_cost(source, target, original, changed, cost) % 1000000007 + round) % 1000000007;
        }
    }
    println!("{} cases of 1000 letters and 100 rules, {} rounds: checksum {}", count, rounds, check);
}
