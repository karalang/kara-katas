// LeetCode #3321 -- the bench in Rust, the ★ arm: two `BTreeSet`s of
// (count, value) pairs, `top` the x best with their sum kept and `rest`
// the others; a value's pair taken out before its count changes and put
// back after, and the two rebalanced. The counts in a `HashMap`. 12
// arrays of 100000 numbers.
use std::collections::{BTreeSet, HashMap};

struct Window {
    top: BTreeSet<(i64, i64)>,
    rest: BTreeSet<(i64, i64)>,
    sum: i64,
    x: usize,
}

fn take_out(w: &mut Window, pair: (i64, i64)) {
    if w.top.remove(&pair) {
        w.sum -= pair.0 * pair.1;
    } else {
        w.rest.remove(&pair);
    }
}

fn put_in(w: &mut Window, pair: (i64, i64)) {
    w.top.insert(pair);
    w.sum += pair.0 * pair.1;
    if w.top.len() > w.x {
        let low = *w.top.first().unwrap();
        w.top.remove(&low);
        w.sum -= low.0 * low.1;
        w.rest.insert(low);
    }
}

fn settle(w: &mut Window) {
    while w.top.len() < w.x && !w.rest.is_empty() {
        let high = *w.rest.last().unwrap();
        w.rest.remove(&high);
        put_in(w, high);
    }
    if let (Some(&low), Some(&high)) = (w.top.first(), w.rest.last()) {
        if high > low {
            w.top.remove(&low);
            w.sum -= low.0 * low.1;
            w.rest.remove(&high);
            w.rest.insert(low);
            put_in(w, high);
        }
    }
}

fn find_x_sum(nums: &[i64], k: usize, x: usize) -> Vec<i64> {
    let mut count: HashMap<i64, i64> = HashMap::new();
    let mut w = Window { top: BTreeSet::new(), rest: BTreeSet::new(), sum: 0, x };
    let mut sums: Vec<i64> = Vec::new();
    for i in 0..nums.len() {
        let v = nums[i];
        let c = *count.get(&v).unwrap_or(&0);
        if c > 0 {
            take_out(&mut w, (c, v));
        }
        count.insert(v, c + 1);
        put_in(&mut w, (c + 1, v));
        if i >= k {
            let u = nums[i - k];
            let d = count[&u];
            take_out(&mut w, (d, u));
            if d > 1 {
                count.insert(u, d - 1);
                w.rest.insert((d - 1, u));
            } else {
                count.remove(&u);
            }
        }
        settle(&mut w);
        if i + 1 >= k {
            sums.push(w.sum);
        }
    }
    sums
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(seed: &mut i64, top: i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    1 + (a * 32768 + b) % top
}

fn main() {
    // 12 arrays of 100000 numbers, the constraints' most, each from 1 to a
    // top of 10^9, 10^4 or 100 in turn, with k from 1 to 100000 and x from
    // 1 to the smaller of k and 1000, all drawn before any is answered
    let mut seed: i64 = 3321;
    let tops = [1000000000i64, 10000, 100];
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for i in 0..12 {
        let top = tops[i % 3];
        let nums: Vec<i64> = (0..100000).map(|_| draw(&mut seed, top)).collect();
        let k = 1 + next_random(&mut seed) % 100000;
        let x = 1 + next_random(&mut seed) % k.min(1000);
        cases.push((nums, k, x));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (nums, k, x) in &cases {
        for s in find_x_sum(nums, *k as usize, *x as usize) {
            total += s;
            check = (check * 31 + s) % 1000000007;
        }
    }
    println!("{} arrays of 100000 numbers: sum {}, checksum {}", cases.len(), total, check);
}
