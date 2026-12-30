// Bench for LeetCode #3715: the star arm
// on 50 cases generated in the loop, each
// a 3000-node random recursive tree
// (parent of i drawn from 0..i, edge
// direction drawn) with values from a
// 20-value pool, from the LCG seeded
// 3715 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases. Each
// case sieves smallest prime factors,
// reduces values to squarefree kernels
// and runs the iterative DFS path map;
// generation is inside the timed region
// for every implementation. The sink
// folds each answer with fold(check,
// ans) = (check * 131 + ans) %
// 1000000007 and prints "50 cases:
// checksum N".
//

use std::collections::HashMap;

fn sum_of_ancestors(
    n: i64,
    edges: &Vec<Vec<i64>>,
    nums: &Vec<i64>,
) -> i64 {
    if n <= 1 || nums.is_empty() {
        return 0;
    }
    let mut maxv: i64 = 1;
    for x in nums.iter() {
        if *x > maxv {
            maxv = *x;
        }
    }
    let mut spf: Vec<i64> =
        vec![0; (maxv + 1) as usize];
    if maxv >= 1 {
        spf[1] = 1;
    }
    for i in 2..maxv + 1 {
        if spf[i as usize] == 0 {
            spf[i as usize] = i;
            let mut j = i * i;
            while j <= maxv {
                if spf[j as usize] == 0 {
                    spf[j as usize] = i;
                }
                j += i;
            }
        }
    }
    let mut kernels: Vec<i64> = Vec::new();
    for x in nums.iter() {
        let mut rest = *x;
        let mut kernel: i64 = 1;
        while rest > 1 {
            let p = spf[rest as usize];
            if kernel % p == 0 {
                kernel /= p;
            } else {
                kernel *= p;
            }
            rest /= p;
        }
        kernels.push(kernel);
    }
    let mut adj: Vec<Vec<i64>> =
        vec![Vec::new(); n as usize];
    for e in edges.iter() {
        adj[e[0] as usize].push(e[1]);
        adj[e[1] as usize].push(e[0]);
    }
    let mut counts: HashMap<i64, i64> =
        HashMap::new();
    let mut stack: Vec<(i64, i64, i64)> =
        vec![(0, -1, 0)];
    let mut ans: i64 = 0;
    while let Some((node, parent, stage)) =
        stack.pop()
    {
        let k = kernels[node as usize];
        if stage == 1 {
            *counts.entry(k).or_insert(0) -= 1;
        } else {
            ans += *counts.get(&k).unwrap_or(&0);
            *counts.entry(k).or_insert(0) += 1;
            stack.push((node, parent, 1));
            for v in adj[node as usize].iter() {
                if *v != parent {
                    stack.push((*v, node, 0));
                }
            }
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let pool: Vec<i64> = vec![
        1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 25,
        27, 32, 36, 49, 50, 72, 98, 100, 192,
    ];
    let mut seed: i64 = 3715;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let mut edges: Vec<Vec<i64>> =
            Vec::new();
        for i in 1..3000i64 {
            let parent =
                next_random(&mut seed) % i;
            if next_random(&mut seed) % 2 == 0 {
                edges.push(vec![parent, i]);
            } else {
                edges.push(vec![i, parent]);
            }
        }
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..3000 {
            let k = (next_random(&mut seed)
                % pool.len() as i64)
                as usize;
            nums.push(pool[k]);
        }
        check = (check * 131
            + sum_of_ancestors(3000, &edges,
                &nums))
            % 1000000007;
    }
    println!("50 cases: checksum {}", check);
}
