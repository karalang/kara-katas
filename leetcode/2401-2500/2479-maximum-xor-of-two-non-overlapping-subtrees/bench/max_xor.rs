// LeetCode #2479 bench -- Rust: the star arm (subtree
// sums plus a binary trie of finished, disjoint subtrees,
// queried before descending and inserted after) on 24
// random cases from the LCG: 500..1999 nodes each, node
// i > 0 hung on a uniform earlier parent, values
// 1 + (hi % 30000) * 32768 + lo from two LCG draws, so
// up to about 10^9 as in the constraints.

fn trie_insert(next0: &mut Vec<i64>, next1: &mut Vec<i64>, x: i64) {
    let mut node = 0usize;
    let mut bit = 47;
    while bit >= 0 {
        if (x >> bit) & 1 == 0 {
            if next0[node] < 0 {
                next0[node] = next0.len() as i64;
                next0.push(-1);
                next1.push(-1);
            }
            node = next0[node] as usize;
        } else {
            if next1[node] < 0 {
                next1[node] = next1.len() as i64;
                next0.push(-1);
                next1.push(-1);
            }
            node = next1[node] as usize;
        }
        bit -= 1;
    }
}

fn trie_query(next0: &[i64], next1: &[i64], x: i64) -> i64 {
    let mut node = 0usize;
    let mut best: i64 = 0;
    let mut bit = 47;
    while bit >= 0 {
        if (x >> bit) & 1 == 0 {
            if next1[node] >= 0 {
                best |= 1 << bit;
                node = next1[node] as usize;
            } else {
                node = next0[node] as usize;
            }
        } else {
            if next0[node] >= 0 {
                best |= 1 << bit;
                node = next0[node] as usize;
            } else {
                node = next1[node] as usize;
            }
        }
        bit -= 1;
    }
    best
}

fn max_xor(n: i64, edges: &[(i64, i64)], values: &[i64]) -> i64 {
    if n < 2 {
        return 0;
    }
    let n = n as usize;
    let mut adjacent: Vec<Vec<i64>> = vec![Vec::new(); n];
    for &(a, b) in edges {
        adjacent[a as usize].push(b);
        adjacent[b as usize].push(a);
    }
    let mut parent: Vec<i64> = vec![-1; n];
    let mut order: Vec<i64> = Vec::new();
    let mut stack: Vec<i64> = vec![0];
    parent[0] = 0;
    while let Some(node) = stack.pop() {
        order.push(node);
        for &child in &adjacent[node as usize] {
            if parent[child as usize] < 0 {
                parent[child as usize] = node;
                stack.push(child);
            }
        }
    }
    let mut sums: Vec<i64> = values.to_vec();
    for &node in order.iter().rev() {
        if node != 0 {
            sums[parent[node as usize] as usize] += sums[node as usize];
        }
    }
    let mut next0: Vec<i64> = vec![-1];
    let mut next1: Vec<i64> = vec![-1];
    let mut inserted = 0;
    let mut best: i64 = 0;
    let mut nodes: Vec<i64> = vec![0];
    let mut parents: Vec<i64> = vec![-1];
    let mut states: Vec<i64> = vec![0];
    while let Some(node) = nodes.pop() {
        let par = parents.pop().unwrap();
        let state = states.pop().unwrap();
        if state == 1 {
            trie_insert(&mut next0, &mut next1, sums[node as usize]);
            inserted += 1;
        } else {
            if inserted > 0 {
                let got = trie_query(&next0, &next1, sums[node as usize]);
                if got > best {
                    best = got;
                }
            }
            nodes.push(node);
            parents.push(par);
            states.push(1);
            for &child in &adjacent[node as usize] {
                if child != par {
                    nodes.push(child);
                    parents.push(node);
                    states.push(0);
                }
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2479;
    let mut check: i64 = 0;
    for _ in 0..24 {
        let n = 500 + next_random(&mut seed) % 1500;
        let mut edges: Vec<(i64, i64)> = Vec::new();
        for i in 1..n {
            edges.push((next_random(&mut seed) % i, i));
        }
        let mut values: Vec<i64> = Vec::new();
        for _ in 0..n {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            values.push(1 + (hi % 30000) * 32768 + lo);
        }
        let got = max_xor(n, &edges, &values);
        check = (check * 131 + got) % 1000000007;
    }
    println!("24 random cases: checksum {}", check);
}
