// LeetCode #1900: The Earliest and Latest Rounds Where Players Compete --
// the bench in Rust: the ★ arm over 73080 calls, twenty times the number
// of inputs the constraints allow, every input listed once and each call's
// drawn from the checksum so far.
use std::collections::HashMap;

fn next_rounds(n: i64, a: i64, b: i64) -> Vec<(i64, i64)> {
    let mut reach: Vec<(i64, i64)> = vec![(0, 0)];
    let place = |w: i64, x: i64, y: i64| {
        if w < a {
            (x + 1, y)
        } else if w < b {
            (x, y + 1)
        } else {
            (x, y)
        }
    };
    for p in 1..n / 2 + 1 {
        let q = n + 1 - p;
        if p == a || p == b || q == a || q == b {
            continue;
        }
        let mut next: Vec<(i64, i64)> = Vec::new();
        for &(x, y) in reach.iter() {
            for w in [p, q] {
                let pair = place(w, x, y);
                if !next.contains(&pair) {
                    next.push(pair);
                }
            }
        }
        reach = next;
    }
    if n % 2 == 1 {
        let c = (n + 1) / 2;
        if c != a && c != b {
            reach = reach.iter().map(|&(x, y)| place(c, x, y)).collect();
        }
    }
    reach.iter().map(|&(x, y)| (x + 1, x + y + 2)).collect()
}

fn rounds(n: i64, a: i64, b: i64, memo: &mut HashMap<(i64, i64, i64), (i64, i64)>) -> (i64, i64) {
    if a + b == n + 1 {
        return (1, 1);
    }
    if let Some(&r) = memo.get(&(n, a, b)) {
        return r;
    }
    let mut earliest = i64::MAX;
    let mut latest = 0;
    for (a2, b2) in next_rounds(n, a, b) {
        let (e, l) = rounds((n + 1) / 2, a2, b2, memo);
        earliest = earliest.min(e + 1);
        latest = latest.max(l + 1);
    }
    memo.insert((n, a, b), (earliest, latest));
    (earliest, latest)
}

fn earliest_and_latest(n: i64, first_player: i64, second_player: i64) -> Vec<i64> {
    let mut memo = HashMap::new();
    let (e, l) = rounds(n, first_player, second_player, &mut memo);
    vec![e, l]
}

fn main() {
    let mut inputs: Vec<(i64, i64, i64)> = Vec::new();
    for n in 2..29 {
        for a in 1..n {
            for b in a + 1..n + 1 {
                inputs.push((n, a, b));
            }
        }
    }
    let mut check: i64 = 0;
    for call in 0..73080i64 {
        let (n, a, b) = inputs[((check * 7 + call) % inputs.len() as i64) as usize];
        let r = earliest_and_latest(n, a, b);
        check = (check * 31 + r[0] * 7 + r[1]) % 1000000007;
    }
    println!("73080 calls: checksum {}", check);
}
