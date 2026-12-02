// LeetCode #2561 bench, Rust: the ★ arm (a HashMap of each cost's
// balance, then the cheapest half of the moving fruits paid for) over 50
// pairs of baskets of 20000 fruits, 3 passes.

use std::collections::HashMap;

fn min_cost(basket1: &[i64], basket2: &[i64]) -> i64 {
    let mut balance: HashMap<i64, i64> = HashMap::new();
    let mut cheapest = basket1[0];
    for &x in basket1 {
        *balance.entry(x).or_insert(0) += 1;
        cheapest = cheapest.min(x);
    }
    for &x in basket2 {
        *balance.entry(x).or_insert(0) -= 1;
        cheapest = cheapest.min(x);
    }
    let mut moving: Vec<i64> = Vec::new();
    for (&cost, &surplus) in &balance {
        if surplus % 2 != 0 {
            return -1;
        }
        for _ in 0..surplus.abs() / 2 {
            moving.push(cost);
        }
    }
    moving.sort();
    moving.iter().take(moving.len() / 2).map(|&x| x.min(2 * cheapest)).sum()
}

fn main() {
    let mut seed: i64 = 2561;
    let mut next_random = move || {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        seed / 65536
    };
    let pool: Vec<i64> = (0..2000)
        .map(|_| {
            let a = next_random();
            (a * 32768 + next_random()) % 1000000000 + 1
        })
        .collect();
    let mut pairs: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for _ in 0..50 {
        let mut all: Vec<i64> = Vec::new();
        for _ in 0..20000 {
            let cost = pool[(next_random() % 2000) as usize];
            all.push(cost);
            all.push(cost);
        }
        for i in (1..40000i64).rev() {
            let a = next_random();
            let j = (a * 32768 + next_random()) % (i + 1);
            all.swap(i as usize, j as usize);
        }
        let second = all.split_off(20000);
        pairs.push((all, second));
    }
    let n = pairs.len() as i64;
    let mut check: i64 = 0;
    for pass in 0..3 {
        for (b1, b2) in pairs.iter_mut() {
            for _ in 0..500 {
                let i = (next_random() % 20000) as usize;
                let j = (next_random() % 20000) as usize;
                std::mem::swap(&mut b1[i], &mut b2[j]);
            }
        }
        let start = check % n;
        for i in 0..n {
            let (b1, b2) = &pairs[((start + i) % n) as usize];
            let a = min_cost(b1, b2);
            check = (check * 31 + a + pass) % 1000000007;
        }
    }
    println!("3 passes over 50 pairs of 20000 fruits: checksum {check}");
}
