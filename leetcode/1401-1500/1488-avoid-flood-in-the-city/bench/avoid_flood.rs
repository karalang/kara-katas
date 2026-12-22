// LeetCode #1488 bench -- Rust: the ★ arm (BTreeSet of dry days,
// HashMap of last rain) on 20 rounds of 100000 days: 50000 rain/dry
// pairs, lakes 1..10000 from the LCG.
use std::collections::{BTreeSet, HashMap};

fn avoid_flood(rains: &[i64]) -> Vec<i64> {
    let mut ans = Vec::with_capacity(rains.len());
    let mut dry = BTreeSet::new();
    for (i, &lake) in rains.iter().enumerate() {
        if lake == 0 {
            dry.insert(i as i64);
            ans.push(1);
        } else {
            ans.push(-1);
        }
    }
    let mut last: HashMap<i64, i64> = HashMap::new();
    for (i, &lake) in rains.iter().enumerate() {
        if lake > 0 {
            if let Some(&prev) = last.get(&lake) {
                let chosen = dry.range(prev + 1..).next().copied();
                match chosen {
                    Some(d) if d < i as i64 => {
                        ans[d as usize] = lake;
                        dry.remove(&d);
                    }
                    _ => return Vec::new(),
                }
            }
            last.insert(lake, i as i64);
        }
    }
    ans
}

fn main() {
    let mut seed: i64 = 1488;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let mut rains = Vec::with_capacity(100000);
        for _ in 0..50000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            rains.push(1 + (seed / 65536) % 10000);
            rains.push(0);
        }
        let ans = avoid_flood(&rains);
        check = (check * 131 + ans.len() as i64 + 2) % 1000000007;
        for x in ans {
            check = (check * 131 + x + 2) % 1000000007;
        }
    }
    println!("20 rounds of 100000 days: checksum {}", check);
}
