// Bench for LeetCode #3690: the star arm on
// 1000 cases generated in the loop. The LCG
// seeded 3690 -- state = (state * 1103515245
// + 12345) % 2147483648, each draw state /
// 65536 after one step -- continues across
// cases, and each case is two independent
// Fisher-Yates shuffles of [0, 1, 2, 3, 4, 5]
// (the n = 6 ceiling; the values are just
// labels), j uniform in 0..i for i from 5
// down to 1. Each case runs the star BFS --
// VecDeque queue, HashSet<Vec<i64>> visited,
// leftward moves only -- and the answer x
// folds into the sink as check = (check *
// 131 + x) % 1000000007. Generation is
// inside the timed region for every
// implementation. Prints "1000 cases:
// checksum N".
//

use std::collections::{HashSet, VecDeque};

fn split_merge(nums1: &[i64], nums2: &[i64])
        -> i64 {
    if nums1 == nums2 {
        return 0;
    }
    let n = nums1.len();
    let mut visited: HashSet<Vec<i64>> =
        HashSet::new();
    visited.insert(nums1.to_vec());
    let mut queue: VecDeque<(Vec<i64>, i64)> =
        VecDeque::new();
    queue.push_back((nums1.to_vec(), 0));
    while let Some((cur, d)) = queue.pop_front() {
        for l in 0..n {
            for r in l..n {
                for p in 0..l {
                    let mut next: Vec<i64> =
                        Vec::new();
                    next.extend_from_slice(&cur[0..p]);
                    next.extend_from_slice(
                        &cur[l..r + 1]);
                    next.extend_from_slice(&cur[p..l]);
                    next.extend_from_slice(
                        &cur[r + 1..n]);
                    if next == nums2 {
                        return d + 1;
                    }
                    if !visited.contains(&next) {
                        visited.insert(next.clone());
                        queue.push_back((next, d + 1));
                    }
                }
            }
        }
    }
    -1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn shuffled(seed: &mut i64) -> Vec<i64> {
    let mut out: Vec<i64> = vec![0, 1, 2, 3, 4, 5];
    let mut i: i64 = 5;
    while i > 0 {
        let j = (next_random(seed) % (i + 1))
            as usize;
        out.swap(i as usize, j);
        i -= 1;
    }
    out
}

fn main() {
    let mut seed: i64 = 3690;
    let mut check: i64 = 0;
    for _case in 0..1000 {
        let a = shuffled(&mut seed);
        let b = shuffled(&mut seed);
        let ans = split_merge(&a, &b);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("1000 cases: checksum {}", check);
}
