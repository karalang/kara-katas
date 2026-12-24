// LeetCode #3510 bench -- Rust: the star arm
// (a BinaryHeap of Reverse (sum, left index)
// pairs over prev/next/alive linked-list
// arrays, a descent count, and lazy
// stale-entry validation) on 5 random cases
// of 100000 values in -1000000000..=1000000000
// from the LCG (seed 3510; each value
// combining two LCG outputs). Random signed
// values merge almost all the way down to
// one element, so each case does about
// 100000 merges. Generation is inside the
// timed region. The checksum folds in each
// answer.
use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn minimum_pair_removal(nums: &[i64]) -> i64 {
    let n = nums.len();
    if n <= 1 {
        return 0;
    }
    let mut val: Vec<i64> = nums.to_vec();
    let mut prev: Vec<i64> =
        (0..n).map(|i| i as i64 - 1).collect();
    let mut next: Vec<i64> =
        (0..n).map(|i| i as i64 + 1).collect();
    next[n - 1] = -1;
    let mut alive = vec![true; n];
    let mut heap: BinaryHeap<Reverse<(i64, i64)>> =
        BinaryHeap::new();
    let mut descents: i64 = 0;
    for i in 0..n - 1 {
        if val[i] > val[i + 1] {
            descents += 1;
        }
        heap.push(Reverse((val[i] + val[i + 1], i as i64)));
    }
    let mut ops: i64 = 0;
    while descents > 0 {
        let Reverse((sum, left)) = heap.pop().unwrap();
        let l = left as usize;
        if !alive[l] {
            continue;
        }
        let right = next[l];
        if right < 0 || !alive[right as usize] {
            continue;
        }
        let r = right as usize;
        if sum != val[l] + val[r] {
            continue;
        }
        let before = prev[l];
        let after = next[r];
        if before >= 0 && val[before as usize] > val[l] {
            descents -= 1;
        }
        if val[l] > val[r] {
            descents -= 1;
        }
        if after >= 0 && val[r] > val[after as usize] {
            descents -= 1;
        }
        val[l] += val[r];
        alive[r] = false;
        next[l] = after;
        if after >= 0 {
            prev[after as usize] = left;
        }
        if before >= 0 {
            if val[before as usize] > val[l] {
                descents += 1;
            }
            heap.push(Reverse(
                (val[before as usize] + val[l], before)));
        }
        if after >= 0 {
            if val[l] > val[after as usize] {
                descents += 1;
            }
            heap.push(Reverse(
                (val[l] + val[after as usize], left)));
        }
        ops += 1;
    }
    ops
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn next_big(seed: &mut i64) -> i64 {
    (next_random(seed) * 32768 + next_random(seed))
        % 2000000001
        - 1000000000
}

fn main() {
    let mut seed: i64 = 3510;
    let mut check: i64 = 0;
    for _case in 0..5 {
        let nums: Vec<i64> = (0..100000)
            .map(|_| next_big(&mut seed))
            .collect();
        let got = minimum_pair_removal(&nums);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("5 random cases: checksum {}", check);
}
