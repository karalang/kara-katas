// LeetCode #2548 bench -- Rust: the star arm (exact
// cross-multiplication sort by unit price, greedy fill)
// on 20 random cases from the LCG: 1..32768 items each,
// price and weight 1..10000, capacity half the total
// weight so about half the items are taken and the sort
// is the work.

use std::cmp::Ordering;

fn max_price(items: &[[i64; 2]], capacity: i64) -> f64 {
    if capacity < 0 {
        return -1.0;
    }
    if capacity == 0 {
        return 0.0;
    }
    let mut sorted: Vec<[i64; 2]> = items.to_vec();
    sorted.sort_by(|a, b| {
        let left = b[0] * a[1];
        let right = a[0] * b[1];
        if left != right {
            left.cmp(&right)
        } else if a[0] != b[0] {
            b[0].cmp(&a[0])
        } else {
            a[1].cmp(&b[1])
        }
    });
    let _ = Ordering::Equal;
    let mut remaining = capacity;
    let mut ans = 0.0f64;
    for item in &sorted {
        if remaining == 0 {
            break;
        }
        let take = item[1].min(remaining);
        ans += take as f64 * item[0] as f64 / item[1] as f64;
        remaining -= take;
    }
    if remaining > 0 {
        -1.0
    } else {
        ans
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn scaled(ans: f64) -> i64 {
    if ans < 0.0 {
        -1
    } else {
        (ans * 100000.0 + 0.5).floor() as i64
    }
}

fn main() {
    let mut seed: i64 = 2548;
    let mut check: i64 = 0;
    for _ in 0..20 {
        let n = 1 + next_random(&mut seed) % 32768;
        let mut items: Vec<[i64; 2]> = Vec::new();
        let mut total_weight: i64 = 0;
        for _ in 0..n {
            let price = 1 + next_random(&mut seed) % 10000;
            let weight = 1 + next_random(&mut seed) % 10000;
            total_weight += weight;
            items.push([price, weight]);
        }
        let got = scaled(max_price(&items, total_weight / 2));
        check = (check * 131 + got) % 1000000007;
    }
    println!("20 random cases: checksum {}", check);
}
