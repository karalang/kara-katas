// LeetCode #3387 bench -- mirrors amount.kara: each day's pairs a graph
// both ways, a breadth-first walk from the starting currency finding how
// much of each currency one unit buys, in a HashMap; the answer the most
// any currency carries over, first[c] / second[c], and 1 with no
// conversion at all.

use std::collections::{HashMap, VecDeque};

fn reach(start: &String, pairs: &[Vec<String>], rates: &[f64]) -> HashMap<String, f64> {
    let mut near: HashMap<String, Vec<(String, f64)>> = HashMap::new();
    for (pair, &rate) in pairs.iter().zip(rates.iter()) {
        near.entry(pair[0].clone()).or_insert(Vec::new()).push((pair[1].clone(), rate));
        near.entry(pair[1].clone()).or_insert(Vec::new()).push((pair[0].clone(), 1.0 / rate));
    }
    let mut amount: HashMap<String, f64> = HashMap::new();
    amount.insert(start.clone(), 1.0);
    let mut queue: VecDeque<String> = VecDeque::new();
    queue.push_back(start.clone());
    while let Some(at) = queue.pop_front() {
        let here = amount[&at];
        if let Some(edges) = near.get(&at) {
            for (to, rate) in edges.iter() {
                if !amount.contains_key(to) {
                    amount.insert(to.clone(), here * rate);
                    queue.push_back(to.clone());
                }
            }
        }
    }
    amount
}

fn max_amount(initial_currency: String, pairs1: Vec<Vec<String>>, rates1: Vec<f64>, pairs2: Vec<Vec<String>>, rates2: Vec<f64>) -> f64 {
    let first = reach(&initial_currency, &pairs1, &rates1);
    let second = reach(&initial_currency, &pairs2, &rates2);
    let mut best: f64 = 1.0;
    for (currency, bought) in first.iter() {
        if let Some(back) = second.get(currency) {
            best = best.max(bought / back);
        }
    }
    best
}

// ---- the bench --------------------------------------------------------

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn forest(seed: &mut i64, n: usize) -> (Vec<Vec<String>>, Vec<f64>) {
    let mut names: Vec<String> = ["EUR", "USD", "JPY", "GBP", "CHF", "NGN", "INR", "CAD", "AUD", "SEK", "NOK", "MXN"].iter().map(|s| s.to_string()).collect();
    for i in (1..12usize).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        names.swap(i, j);
    }
    let mut pairs: Vec<Vec<String>> = Vec::new();
    let mut rates: Vec<f64> = Vec::new();
    for k in 0..n {
        let child = names[k + 1].clone();
        let parent = names[(next_random(seed) % (k as i64 + 1)) as usize].clone();
        if next_random(seed) % 2 == 0 {
            pairs.push(vec![parent, child]);
        } else {
            pairs.push(vec![child, parent]);
        }
        rates.push(1.0 + (next_random(seed) % 5) as f64 * 0.25);
    }
    (pairs, rates)
}

fn main() {
    // 100 pairs of days of 10 pairs each, the constraints' most, over 12
    // currencies, rates from 1.0 to 2.0 in steps of 0.25, drawn once; then
    // 450000 rounds, the r-th setting one first-day rate anew and asking
    // again
    let mut seed = 3387;
    let mut days: Vec<(Vec<Vec<String>>, Vec<f64>, Vec<Vec<String>>, Vec<f64>)> = Vec::new();
    for _ in 0..100 {
        let (pairs1, rates1) = forest(&mut seed, 10);
        let (pairs2, rates2) = forest(&mut seed, 10);
        days.push((pairs1, rates1, pairs2, rates2));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..450000usize {
        let d = r % 100;
        days[d].1[r * 7 % 10] = 1.0 + (next_random(&mut seed) % 5) as f64 * 0.25;
        let (pairs1, rates1, pairs2, rates2) = days[d].clone();
        let got = (max_amount("EUR".to_string(), pairs1, rates1, pairs2, rates2) * 1000.0 + 0.5).floor() as i64;
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    println!("450000 rounds over 100 pairs of days: sum {}, checksum {}", total, check);
}
