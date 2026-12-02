// LeetCode #3066 -- the bench twin of merge.kara in Rust: a
// `BinaryHeap<Reverse<i64>>`, pushed one value at a time.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_operations(nums: &[i64], k: i64) -> i64 {
    let mut heap: BinaryHeap<Reverse<i64>> = BinaryHeap::new();
    for &v in nums {
        heap.push(Reverse(v));
    }
    let mut ops = 0;
    while heap.peek().unwrap().0 < k {
        let Reverse(x) = heap.pop().unwrap();
        let Reverse(y) = heap.pop().unwrap();
        heap.push(Reverse(2 * x + y));
        ops += 1;
    }
    ops
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (2000usize, 1000, 3i64);
    let mut seed = 3066;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    let mut ks: Vec<i64> = Vec::new();
    for _ in 0..count {
        let nums: Vec<i64> = (0..size)
            .map(|_| {
                let hi = next_random(&mut seed);
                1 + (hi * 32768 + next_random(&mut seed)) % 1000000
            })
            .collect();
        let hi = next_random(&mut seed);
        ks.push(1 + (hi * 32768 + next_random(&mut seed)) % 3000000);
        cases.push(nums);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for c in 0..count {
            let ops = min_operations(&cases[c], ks[c] + round);
            check = (check * 31 + ops + round) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, size, rounds, check);
}
