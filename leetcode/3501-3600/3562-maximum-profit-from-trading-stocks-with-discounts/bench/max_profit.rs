// LeetCode #3562 bench -- Rust: the
// star arm (recursive tree DP with
// knapsack profile merging: each
// employee returns full-price and
// discounted budget profiles, children
// merged from the matching row) on 48
// cases at n = 160, budget = 80,
// generated in the loop from the LCG
// (seed 3562): each employee i >= 2
// draws a boss in 1..i (a random
// recursive tree), then present and
// future are drawn in 1..=50.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got % 1000000007 + 1) % 1000000007.

fn merge_profiles(a: &[i64], b: &[i64],
        budget: i64) -> Vec<i64> {
    let mut merged =
        vec![0; (budget + 1) as usize];
    for total in 0..(budget + 1) {
        let mut best = a[total as usize]
            + b[0];
        for split in 1..(total + 1) {
            best = best.max(
                a[(total - split) as usize]
                    + b[split as usize]);
        }
        merged[total as usize] = best;
    }
    merged
}

fn subtree_profiles(u: i64,
        children: &[Vec<i64>],
        present: &[i64], future: &[i64],
        budget: i64) -> (Vec<i64>, Vec<i64>) {
    let mut skip =
        vec![0; (budget + 1) as usize];
    let mut buy_children =
        vec![0; (budget + 1) as usize];
    for &v in &children[u as usize] {
        let (child_full, child_discounted) =
            subtree_profiles(v, children,
                present, future, budget);
        skip = merge_profiles(&skip,
            &child_full, budget);
        buy_children = merge_profiles(
            &buy_children, &child_discounted,
            budget);
    }
    let mut full =
        vec![0; (budget + 1) as usize];
    let mut discounted =
        vec![0; (budget + 1) as usize];
    let half = present[u as usize] / 2;
    for b in 0..(budget + 1) {
        full[b as usize] = skip[b as usize];
        if b >= present[u as usize] {
            full[b as usize] =
                full[b as usize].max(
                    buy_children[(b
                        - present[u as usize])
                        as usize]
                        + future[u as usize]
                        - present[u as usize]);
        }
        discounted[b as usize] =
            skip[b as usize];
        if b >= half {
            discounted[b as usize] =
                discounted[b as usize].max(
                    buy_children[(b - half)
                        as usize]
                        + future[u as usize]
                        - half);
        }
    }
    (full, discounted)
}

fn max_profit(n: i64, present: &[i64],
        future: &[i64],
        hierarchy: &[Vec<i64>],
        budget: i64) -> i64 {
    let mut children: Vec<Vec<i64>> =
        vec![Vec::new(); n as usize];
    for e in hierarchy {
        children[(e[0] - 1) as usize]
            .push(e[1] - 1);
    }
    let (root, _discounted) =
        subtree_profiles(0, &children,
            present, future, budget);
    root[budget as usize]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3562;
    let mut check: i64 = 0;
    for _case in 0..48 {
        let n = 160;
        let mut hierarchy: Vec<Vec<i64>> =
            Vec::new();
        for i in 2..(n + 1) {
            let boss = 1
                + next_random(&mut seed)
                    % (i - 1);
            hierarchy.push(vec![boss, i]);
        }
        let mut present: Vec<i64> = Vec::new();
        for _i in 0..n {
            present.push(
                1 + next_random(&mut seed) % 50);
        }
        let mut future: Vec<i64> = Vec::new();
        for _i in 0..n {
            future.push(
                1 + next_random(&mut seed) % 50);
        }
        let got = max_profit(n, &present,
            &future, &hierarchy, 80);
        check = (check * 131
            + got % 1000000007 + 1)
            % 1000000007;
    }
    println!("48 cases: checksum {}", check);
}
