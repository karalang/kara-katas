// LeetCode #1851: Minimum Interval to Include Each Query -- the bench in
// Rust: the ★ arm, a `BinaryHeap` of `Reverse` as the queue, over 20
// calls, each on the first 50000 to 99999 of one list of 10^5 intervals,
// with ends up to 10^7 and lengths up to 10^5, and on 5 * 10^4 queries
// from one list of 10^5, both built once, each call's count of intervals
// and the place of its queries drawn from the checksum so far. Each call
// is handed its own copy of its intervals and queries.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_interval(intervals: Vec<Vec<i64>>, queries: Vec<i64>) -> Vec<i64> {
    let mut by_left: Vec<(i64, i64)> = intervals.iter().map(|v| (v[0], v[1])).collect();
    by_left.sort();
    let mut asked: Vec<usize> = (0..queries.len()).collect();
    asked.sort_by_key(|&q| queries[q]);
    let mut open: BinaryHeap<Reverse<(i64, i64)>> = BinaryHeap::new();
    let mut answer = vec![-1i64; queries.len()];
    let mut next = 0;
    for &q in &asked {
        let at = queries[q];
        while next < by_left.len() && by_left[next].0 <= at {
            let (left, right) = by_left[next];
            open.push(Reverse((right - left + 1, right)));
            next += 1;
        }
        while let Some(&Reverse((_, right))) = open.peek() {
            if right >= at {
                break;
            }
            open.pop();
        }
        if let Some(&Reverse((size, _))) = open.peek() {
            answer[q] = size;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide_random(seed: &mut i64) -> i64 {
    let high = next_random(seed);
    high * 32768 + next_random(seed)
}

fn main() {
    let mut seed = 1851;
    let mut intervals: Vec<Vec<i64>> = Vec::new();
    for _ in 0..100000 {
        let left = 1 + wide_random(&mut seed) % 10000000;
        let right = (left + wide_random(&mut seed) % 100000).min(10000000);
        intervals.push(vec![left, right]);
    }
    let queries: Vec<i64> = (0..100000).map(|_| 1 + wide_random(&mut seed) % 10000000).collect();
    let mut check: i64 = 0;
    for call in 0..20i64 {
        let n = (50000 + (check + call) % 50000) as usize;
        let start = ((check * 7 + call) % 50000) as usize;
        let answer = min_interval(intervals[0..n].to_vec(), queries[start..start + 50000].to_vec());
        for a in answer {
            check = (check * 31 + a + 1) % 1000000007;
        }
    }
    println!("20 calls: checksum {}", check);
}
