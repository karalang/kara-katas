// LeetCode #1429 bench -- Rust: the star arm (counts HashMap + lazy
// VecDeque) on 100000 init values and 100000 adds from 0..10000,
// showing every 10 adds, LCG-drawn.
use std::collections::{HashMap, VecDeque};

struct FirstUnique {
    counts: HashMap<i64, i64>,
    queue: VecDeque<i64>,
}

impl FirstUnique {
    fn new() -> Self {
        FirstUnique { counts: HashMap::new(), queue: VecDeque::new() }
    }
    fn add(&mut self, value: i64) {
        let count = self.counts.entry(value).or_insert(0);
        *count += 1;
        if *count == 1 {
            self.queue.push_back(value);
        }
    }
    fn show_first_unique(&mut self) -> i64 {
        while let Some(front) = self.queue.pop_front() {
            if self.counts.get(&front) == Some(&1) {
                self.queue.push_front(front);
                return front;
            }
        }
        -1
    }
}

fn main() {
    let mut seed: i64 = 1429;
    let mut fu = FirstUnique::new();
    for _ in 0..100000 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        fu.add((seed / 65536) % 10000);
    }
    let mut check: i64 = 0;
    for i in 0..100000 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        fu.add((seed / 65536) % 10000);
        if (i + 1) % 10 == 0 {
            check = (check * 131 + fu.show_first_unique() + 1) % 1000000007;
        }
    }
    println!("100000 init, 100000 adds, show every 10: checksum {}", check);
}
