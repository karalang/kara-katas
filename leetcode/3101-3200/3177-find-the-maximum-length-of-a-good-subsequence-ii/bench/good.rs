// Mirror of good.kara's bench (the ★ arm).
use std::collections::HashMap;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn maximum_length(nums: &[i64], k: usize) -> i64 {
    let mut ending: HashMap<i64, Vec<i64>> = HashMap::new();
    let mut overall: Vec<i64> = vec![0; k + 1];
    for &x in nums.iter() {
        let mut mine = ending.get(&x).cloned().unwrap_or_else(|| vec![0; k + 1]);
        for c in (0..=k).rev() {
            mine[c] += 1;
            if c > 0 {
                mine[c] = mine[c].max(overall[c - 1] + 1);
            }
            overall[c] = overall[c].max(mine[c]);
        }
        ending.insert(x, mine);
    }
    overall[k]
}

fn main() {
    let mut seed: i64 = 3177;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for t in 0..100 {
        let spread = 2 + 10 * t;
        arrays.push(
            (0..5000)
                .map(|_| (next_random(&mut seed) * 32768 + next_random(&mut seed)) % spread)
                .collect(),
        );
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for nums in arrays.iter() {
        let best = maximum_length(nums, 50);
        total += best;
        check = (check * 31 + best) % 1000000007;
    }
    println!("100 arrays of 5000 values, k = 50: length sum {}, checksum {}", total, check);
}
