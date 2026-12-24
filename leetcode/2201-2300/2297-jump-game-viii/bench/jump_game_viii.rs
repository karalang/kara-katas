// LeetCode #2297 bench -- Rust: the star arm (monotonic stacks
// build the at-most-two-edges-per-index jump graph, then Dijkstra
// with a BinaryHeap) on 500 random cases from the LCG: n = 2000,
// values and costs in 0..999, interleaved draws.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn min_cost(nums: &[i64], costs: &[i64]) -> i64 {
    let n = nums.len();
    if n <= 1 {
        return 0;
    }
    let mut next_ge = vec![-1i64; n];
    let mut next_lt = vec![-1i64; n];
    let mut ge_stack: Vec<usize> = Vec::new();
    let mut lt_stack: Vec<usize> = Vec::new();
    for i in (0..n).rev() {
        while let Some(&top) = ge_stack.last() {
            if nums[top] < nums[i] {
                ge_stack.pop();
            } else {
                break;
            }
        }
        if let Some(&top) = ge_stack.last() {
            next_ge[i] = top as i64;
        }
        ge_stack.push(i);
        while let Some(&top) = lt_stack.last() {
            if nums[top] >= nums[i] {
                lt_stack.pop();
            } else {
                break;
            }
        }
        if let Some(&top) = lt_stack.last() {
            next_lt[i] = top as i64;
        }
        lt_stack.push(i);
    }
    let mut dist = vec![100000000000000i64; n];
    dist[0] = 0;
    let mut queue: BinaryHeap<Reverse<(i64, usize)>> = BinaryHeap::new();
    queue.push(Reverse((0, 0)));
    while let Some(Reverse((d, u))) = queue.pop() {
        if d != dist[u] {
            continue;
        }
        if u == n - 1 {
            return d;
        }
        for v in [next_ge[u], next_lt[u]] {
            if v >= 0 {
                let v = v as usize;
                let nd = d + costs[v];
                if nd < dist[v] {
                    dist[v] = nd;
                    queue.push(Reverse((nd, v)));
                }
            }
        }
    }
    dist[n - 1]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2297;
    let mut check: i64 = 0;
    for _ in 0..500 {
        let mut nums: Vec<i64> = Vec::new();
        let mut costs: Vec<i64> = Vec::new();
        for _ in 0..2000 {
            nums.push(next_random(&mut seed) % 1000);
            costs.push(next_random(&mut seed) % 1000);
        }
        let got = min_cost(&nums, &costs);
        check = (check * 131 + got) % 1000000007;
    }
    println!("500 random cases: checksum {}", check);
}
