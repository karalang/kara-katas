// LeetCode #2313 bench -- Rust: the star arm (build a Box<Node>
// tree from the level-order array, post-order (cost0, cost1) DP)
// on 100000 random cases from the LCG: depth 2..6, leaf budget
// 2..12, target drawn last.

struct Node {
    val: i64,
    left: Option<Box<Node>>,
    right: Option<Box<Node>>,
}

fn build(level: &[i64], i: usize) -> Option<Box<Node>> {
    if i >= level.len() || level[i] == -1 {
        return None;
    }
    Some(Box::new(Node {
        val: level[i],
        left: build(level, 2 * i + 1),
        right: build(level, 2 * i + 2),
    }))
}

fn post(node: &Option<Box<Node>>) -> (i64, i64) {
    let Some(n) = node else {
        // an absent child of a NOT node: unreachable in a valid
        // tree, priced out of every minimum below
        return (1000000, 1000000);
    };
    match n.val {
        0 => (0, 1),
        1 => (1, 0),
        5 => {
            let (c0, c1) = if n.left.is_some() {
                post(&n.left)
            } else {
                post(&n.right)
            };
            (c1, c0)
        }
        _ => {
            let (l0, l1) = post(&n.left);
            let (r0, r1) = post(&n.right);
            match n.val {
                2 => (l0 + r0, (l1 + r0).min(l0 + r1).min(l1 + r1)),
                3 => ((l0 + r0).min(l0 + r1).min(l1 + r0), l1 + r1),
                _ => ((l0 + r0).min(l1 + r1), (l0 + r1).min(l1 + r0)),
            }
        }
    }
}

fn minimum_flips(level: &[i64], result: bool) -> i64 {
    let (cost0, cost1) = post(&build(level, 0));
    if result {
        cost1
    } else {
        cost0
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fill(seed: &mut i64, a: &mut [i64], i: usize, depth: i64, budget: i64) {
    if depth == 0 || budget == 1 {
        a[i] = next_random(seed) % 2;
        return;
    }
    let k = next_random(seed) % 8;
    if k == 0 {
        a[i] = next_random(seed) % 2;
    } else if k == 1 {
        a[i] = 5;
        let side = (next_random(seed) % 2) as usize;
        fill(seed, a, 2 * i + 1 + side, depth - 1, budget);
    } else {
        a[i] = 2 + (k - 2) % 3;
        let left_budget = 1 + next_random(seed) % (budget - 1);
        fill(seed, a, 2 * i + 1, depth - 1, left_budget);
        fill(seed, a, 2 * i + 2, depth - 1, budget - left_budget);
    }
}

fn random_case(seed: &mut i64) -> (Vec<i64>, bool) {
    let depth = 2 + next_random(seed) % 5;
    let budget = 2 + next_random(seed) % 11;
    let mut slots: i64 = 1;
    for _ in 0..depth + 1 {
        slots *= 2;
    }
    let mut a = vec![-1i64; (slots - 1) as usize];
    fill(seed, &mut a, 0, depth, budget);
    let result = next_random(seed) % 2 == 1;
    (a, result)
}

fn main() {
    let mut seed: i64 = 2313;
    let mut check: i64 = 0;
    for _ in 0..100000 {
        let (level, result) = random_case(&mut seed);
        let got = minimum_flips(&level, result);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100000 random cases: checksum {}", check);
}
