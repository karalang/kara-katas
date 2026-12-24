// LeetCode #3506 bench -- Rust: the star arm
// (a BinaryHeap of Reverse values repeatedly
// joining the two smallest finishing times
// a <= b into split_time + b) on 200 random
// cases of 10000 strains with times in
// 1..=10000 and a split time in 1..=10000
// from the LCG (seed 3506; per case the 10000
// times are drawn first, then the split time).
// Generation is inside the timed region. The
// checksum folds in each answer.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_time(time_req: &[i64], split_time: i64) -> i64 {
    let mut heap: BinaryHeap<Reverse<i64>> =
        time_req.iter().map(|&x| Reverse(x)).collect();
    while heap.len() > 1 {
        heap.pop();
        let Reverse(b) = heap.pop().unwrap();
        heap.push(Reverse(split_time + b));
    }
    heap.pop().unwrap().0
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3506;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let times: Vec<i64> = (0..10000)
            .map(|_| 1 + next_random(&mut seed) % 10000)
            .collect();
        let split = 1 + next_random(&mut seed) % 10000;
        let got = min_time(&times, split);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
