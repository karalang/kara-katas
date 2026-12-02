// LeetCode #2671: Frequency Tracker -- the ★ arm in Rust, benched: a
// `HashMap` of each number's count and a `Vec` of how many numbers have
// each count; the same workload as tracker.kara.

use std::collections::HashMap;

struct FrequencyTracker {
    count: HashMap<i64, i64>,
    having: Vec<i64>,
}

impl FrequencyTracker {
    fn new() -> Self {
        FrequencyTracker { count: HashMap::new(), having: vec![0] }
    }

    fn add(&mut self, number: i64) {
        let c = *self.count.get(&number).unwrap_or(&0);
        if c > 0 {
            self.having[c as usize] -= 1;
        }
        if c as usize + 1 == self.having.len() {
            self.having.push(0);
        }
        self.having[c as usize + 1] += 1;
        self.count.insert(number, c + 1);
    }

    fn delete_one(&mut self, number: i64) {
        let c = *self.count.get(&number).unwrap_or(&0);
        if c == 0 {
            return;
        }
        self.having[c as usize] -= 1;
        if c > 1 {
            self.having[c as usize - 1] += 1;
        }
        self.count.insert(number, c - 1);
    }

    fn has_frequency(&self, frequency: i64) -> bool {
        (frequency as usize) < self.having.len() && self.having[frequency as usize] > 0
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2671i64;
    let pool: Vec<i64> = (0..50000)
        .map(|_| {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            (a * 32768 + b) % 100000 + 1
        })
        .collect();
    let mut tracker = FrequencyTracker::new();
    let mut check: i64 = 0;
    for step in 0..10000000i64 {
        let kind = next_random(&mut seed) % 4;
        if kind == 3 {
            let f = next_random(&mut seed) % 40 + 1;
            let answer = if tracker.has_frequency(f) { 2 } else { 1 };
            check = (check * 1009 + answer + step % 7) % 1000000007;
        } else {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            let number = pool[((a * 32768 + b) % 50000) as usize];
            if kind == 2 {
                tracker.delete_one(number);
            } else {
                tracker.add(number);
            }
        }
    }
    println!("10000000 operations on 50000 numbers: checksum {}", check);
}
