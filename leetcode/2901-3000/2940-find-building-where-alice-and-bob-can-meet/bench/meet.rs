// LeetCode #2940 bench -- mirror of meet.kara: queries that must look
// right of `r` wait there; the buildings are walked from the right with a
// stack of the ones nothing nearer is as tall as, and a binary search
// finds the nearest taller one.
fn leftmost_building_queries(heights: &[i64], queries: &[Vec<i64>]) -> Vec<i64> {
    let n = heights.len();
    let mut answer: Vec<i64> = vec![-1; queries.len()];
    let mut waiting: Vec<Vec<(i64, usize)>> = vec![Vec::new(); n];
    for (q, pair) in queries.iter().enumerate() {
        let l = pair[0].min(pair[1]) as usize;
        let r = pair[0].max(pair[1]) as usize;
        if l == r || heights[l] < heights[r] {
            answer[q] = r as i64;
        } else {
            waiting[r].push((heights[l], q));
        }
    }
    let mut stack: Vec<usize> = Vec::new();
    for r in (0..n).rev() {
        for &(needed, q) in waiting[r].iter() {
            let mut lo = 0;
            let mut hi = stack.len();
            while lo < hi {
                let mid = (lo + hi) / 2;
                if heights[stack[mid]] > needed {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            if lo > 0 {
                answer[q] = stack[lo - 1] as i64;
            }
        }
        while let Some(&top) = stack.last() {
            if heights[top] <= heights[r] {
                stack.pop();
            } else {
                break;
            }
        }
        stack.push(r);
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let count = 10;
    let rounds = 8;
    let mut seed = 2940;
    let mut cases: Vec<(Vec<i64>, Vec<Vec<i64>>)> = Vec::new();
    for _ in 0..count {
        let heights: Vec<i64> = (0..50000)
            .map(|_| {
                let a = next_random(&mut seed);
                let b = next_random(&mut seed);
                1 + (a * 32768 + b) % 1000000000
            })
            .collect();
        let queries: Vec<Vec<i64>> = (0..50000)
            .map(|_| {
                let x = next_random(&mut seed) % 50000;
                let y = next_random(&mut seed) % 50000;
                vec![x, y]
            })
            .collect();
        cases.push((heights, queries));
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for (heights, queries) in cases.iter() {
            for x in leftmost_building_queries(heights, queries) {
                check = (check * 31 + x + 2 + round) % 1000000007;
            }
        }
    }
    println!("{} cases of 50000, {} rounds: checksum {}", count, rounds, check);
}
