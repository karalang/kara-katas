// LeetCode #3470 bench -- Rust: the star arm
// (lexicographic construction with a capped factorial
// table) on 2000 queries from the LCG, n in 90..100
// and k in 1..10^15, at the top of the constraint
// range so the capped counts are the work. Generation
// is inside the timed region; the checksum folds in
// each result's length and then each element.

fn permute(n: i64, k: i64) -> Vec<i64> {
    if n < 1 || k < 1 {
        return Vec::new();
    }
    let cap: i64 = 1000000000000001;
    let mut fact: Vec<i64> = vec![1];
    for i in 1..51 {
        let prev = fact[(i - 1) as usize];
        fact.push(if prev > cap / i { cap } else { prev * i });
    }
    let mut used: Vec<bool> = vec![false; (n + 1) as usize];
    let mut odds = (n + 1) / 2;
    let mut evens = n / 2;
    let mut rank = k;
    // The parity the previous pick forbids; 2 forbids
    // nothing, which is the first position.
    let mut prev_parity = 2;
    let mut out: Vec<i64> = Vec::new();
    for _pos in 0..n {
        let mut picked = 0;
        for v in 1..n + 1 {
            if used[v as usize] || v % 2 == prev_parity {
                continue;
            }
            let rest_odds = odds - v % 2;
            let rest_evens = evens - (1 - v % 2);
            let rest = rest_odds + rest_evens;
            let block = if rest == 0 {
                1
            } else {
                // The next position needs the parity
                // opposite v, filling ceil(rest / 2) of
                // the remaining slots.
                let need = (rest + 1) / 2;
                let feasible = if v % 2 == 1 {
                    rest_evens == need && rest_odds == rest - need
                } else {
                    rest_odds == need && rest_evens == rest - need
                };
                if !feasible {
                    0
                } else if fact[rest_odds as usize] > cap / fact[rest_evens as usize] {
                    cap
                } else {
                    fact[rest_odds as usize] * fact[rest_evens as usize]
                }
            };
            if rank > block {
                rank -= block;
            } else {
                picked = v;
                break;
            }
        }
        if picked == 0 {
            return Vec::new();
        }
        used[picked as usize] = true;
        odds -= picked % 2;
        evens -= 1 - picked % 2;
        prev_parity = picked % 2;
        out.push(picked);
    }
    out
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3470;
    let mut check: i64 = 0;
    for _query in 0..2000 {
        let n = 90 + next_random(&mut seed) % 11;
        let a = next_random(&mut seed);
        let b = next_random(&mut seed);
        let c = next_random(&mut seed);
        let d = next_random(&mut seed);
        let raw = ((a * 32768 + b) * 32768 + c) * 32768 + d;
        let k = 1 + raw % 1000000000000000;
        let result = permute(n, k);
        check = (check * 131 + result.len() as i64) % 1000000007;
        for v in result {
            check = (check * 131 + v) % 1000000007;
        }
    }
    println!("2000 queries: checksum {}", check);
}
