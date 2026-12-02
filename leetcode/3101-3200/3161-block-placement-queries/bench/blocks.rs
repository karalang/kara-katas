// LeetCode #3161 -- the ★ arm in Rust: the obstacles in a BTreeSet with a
// sentinel at 0 (its ranges giving the neighbours), and a max segment
// tree over the line holding at each obstacle the gap back to the one
// before it.
use std::collections::BTreeSet;

fn set_gap(tree: &mut [i64], size: usize, at: usize, gap: i64) {
    let mut i = at + size;
    tree[i] = gap;
    while i > 1 {
        i /= 2;
        tree[i] = tree[2 * i].max(tree[2 * i + 1]);
    }
}

fn largest_gap(tree: &[i64], size: usize, last: usize) -> i64 {
    let mut lo = size;
    let mut hi = last + size + 1;
    let mut best = 0;
    while lo < hi {
        if lo % 2 == 1 {
            best = best.max(tree[lo]);
            lo += 1;
        }
        if hi % 2 == 1 {
            hi -= 1;
            best = best.max(tree[hi]);
        }
        lo /= 2;
        hi /= 2;
    }
    best
}

fn get_results(queries: &[[i64; 3]]) -> Vec<bool> {
    let reach = queries.iter().map(|q| q[1]).max().unwrap() as usize;
    let mut size = 1;
    while size <= reach {
        size *= 2;
    }
    let mut tree = vec![0i64; 2 * size];
    let mut obstacles: BTreeSet<i64> = BTreeSet::new();
    obstacles.insert(0);
    let mut answer = Vec::new();
    for q in queries.iter() {
        let x = q[1];
        let prev = *obstacles.range(..=x).next_back().unwrap();
        if q[0] == 1 {
            set_gap(&mut tree, size, x as usize, x - prev);
            if let Some(&next) = obstacles.range(x + 1..).next() {
                set_gap(&mut tree, size, next as usize, next - x);
            }
            obstacles.insert(x);
        } else {
            answer.push(largest_gap(&tree, size, prev as usize).max(x - prev) >= q[2]);
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % top
}

fn queries_for(q: usize, reach: i64, builds: i64, widest: i64, seed: &mut i64) -> Vec<[i64; 3]> {
    let mut free: Vec<i64> = (1..=reach).collect();
    for i in (1..free.len()).rev() {
        let j = draw(i as i64 + 1, seed) as usize;
        free.swap(i, j);
    }
    let mut queries = Vec::new();
    for k in 0..q {
        if k > 0 && !free.is_empty() && draw(builds, seed) == 0 {
            queries.push([1, free.pop().unwrap(), 0]);
        } else {
            let x = 1 + draw(reach, seed);
            let sz = 1 + draw(widest, seed);
            queries.push([2, x, sz]);
        }
    }
    queries
}

fn main() {
    let mut seed = 3161i64;
    let cases: Vec<Vec<[i64; 3]>> = [(3i64, 50000i64), (4, 1000), (8, 100), (40, 10)]
        .iter()
        .map(|&(builds, widest)| queries_for(150000, 50000, builds, widest, &mut seed))
        .collect();
    let mut fit = 0i64;
    let mut check = 0i64;
    for queries in cases.iter() {
        for (i, &a) in get_results(queries).iter().enumerate() {
            if a {
                fit += 1;
                check = (check * 31 + i as i64 + 1) % 1000000007;
            }
        }
    }
    println!("4 runs of 150000 queries: {} fit, checksum {}", fit, check);
}
