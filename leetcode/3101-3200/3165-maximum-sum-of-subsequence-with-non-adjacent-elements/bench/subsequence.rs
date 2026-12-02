// Mirror of subsequence.kara's bench (the ★ arm).

const MOD: i64 = 1000000007;

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn value(seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    let lo = next_random(seed);
    let v = (hi * 32768 + lo) % 100001;
    if next_random(seed) % 2 == 0 { v } else { -v }
}

// best[2 * first + last]: `first` / `last` 1 when that end may be taken
#[derive(Clone, Copy)]
struct Node {
    best: [i64; 4],
}

fn leaf(v: i64) -> Node {
    Node { best: [0, 0, 0, v.max(0)] }
}

fn join(left: &Node, right: &Node) -> Node {
    let mut best = [0; 4];
    for first in 0..2 {
        for last in 0..2 {
            let through_left = left.best[2 * first + 1] + right.best[last];
            let through_right = left.best[2 * first] + right.best[2 + last];
            best[2 * first + last] = through_left.max(through_right);
        }
    }
    Node { best }
}

fn build(tree: &mut Vec<Node>, nums: &[i64], at: usize, lo: usize, hi: usize) {
    if lo == hi {
        tree[at] = leaf(nums[lo]);
        return;
    }
    let mid = (lo + hi) / 2;
    build(tree, nums, 2 * at, lo, mid);
    build(tree, nums, 2 * at + 1, mid + 1, hi);
    tree[at] = join(&tree[2 * at], &tree[2 * at + 1]);
}

fn update(tree: &mut Vec<Node>, at: usize, lo: usize, hi: usize, pos: usize, v: i64) {
    if lo == hi {
        tree[at] = leaf(v);
        return;
    }
    let mid = (lo + hi) / 2;
    if pos <= mid {
        update(tree, 2 * at, lo, mid, pos, v);
    } else {
        update(tree, 2 * at + 1, mid + 1, hi, pos, v);
    }
    tree[at] = join(&tree[2 * at], &tree[2 * at + 1]);
}

fn maximum_sum_subsequence(nums: &[i64], queries: &[(i64, i64)]) -> i64 {
    let n = nums.len();
    let mut tree: Vec<Node> = (0..4 * n).map(|_| leaf(0)).collect();
    build(&mut tree, nums, 1, 0, n - 1);
    let mut sum = 0;
    for &(pos, x) in queries {
        update(&mut tree, 1, 0, n - 1, pos as usize, x);
        sum = (sum + tree[1].best[3]) % MOD;
    }
    sum
}

fn main() {
    let mut seed: i64 = 3165;
    let mut cases: Vec<(Vec<i64>, Vec<(i64, i64)>)> = Vec::new();
    for _ in 0..3 {
        let nums: Vec<i64> = (0..50000).map(|_| value(&mut seed)).collect();
        let queries: Vec<(i64, i64)> = (0..50000)
            .map(|_| {
                let hi = next_random(&mut seed);
                let lo = next_random(&mut seed);
                let pos = (hi * 32768 + lo) % 50000;
                (pos, value(&mut seed))
            })
            .collect();
        cases.push((nums, queries));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (nums, queries) in cases.iter() {
        let sum = maximum_sum_subsequence(nums, queries);
        total += sum;
        check = (check * 31 + sum) % MOD;
    }
    println!("3 cases of 50000 values and 50000 queries: sum {}, checksum {}", total, check);
}
