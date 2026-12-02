const BITS: i64 = 18;

fn max_genetic_difference(parents: &[i64], queries: &[[i64; 2]]) -> Vec<i64> {
    let n = parents.len();
    let mut children: Vec<Vec<usize>> = vec![Vec::new(); n];
    let mut root = 0;
    for i in 0..n {
        if parents[i] == -1 {
            root = i;
        } else {
            children[parents[i] as usize].push(i);
        }
    }
    let mut at: Vec<Vec<usize>> = vec![Vec::new(); n];
    for (q, query) in queries.iter().enumerate() {
        at[query[0] as usize].push(q);
    }
    let mut answers = vec![0i64; queries.len()];
    let mut next: Vec<usize> = vec![0, 0];
    let mut count: Vec<i64> = vec![0];
    let mut stack: Vec<(usize, bool)> = vec![(root, true)];
    while let Some((node, entering)) = stack.pop() {
        let delta = if entering { 1 } else { -1 };
        let mut t = 0;
        count[0] += delta;
        for b in (0..BITS).rev() {
            let bit = (node >> b) & 1;
            if next[2 * t + bit] == 0 {
                next[2 * t + bit] = count.len();
                count.push(0);
                next.push(0);
                next.push(0);
            }
            t = next[2 * t + bit];
            count[t] += delta;
        }
        if !entering {
            continue;
        }
        for &q in &at[node] {
            let val = queries[q][1];
            let mut t = 0;
            let mut best = 0;
            for b in (0..BITS).rev() {
                let want = (1 - ((val >> b) & 1)) as usize;
                let other = next[2 * t + want];
                if other != 0 && count[other] > 0 {
                    best |= 1 << b;
                    t = other;
                } else {
                    t = next[2 * t + 1 - want];
                }
            }
            answers[q] = best;
        }
        stack.push((node, false));
        for &c in &children[node] {
            stack.push((c, true));
        }
    }
    answers
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn two(seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    a * 32768 + b
}

fn main() {
    let mut seed: i64 = 1938;
    let n: i64 = 100000;
    let mut label: Vec<i64> = (0..n).collect();
    for i in (1..n).rev() {
        let j = two(&mut seed) % (i + 1);
        label.swap(i as usize, j as usize);
    }
    let mut parents = vec![-1i64; n as usize];
    for i in 1..n {
        parents[label[i as usize] as usize] = label[(two(&mut seed) % i) as usize];
    }
    let mut sets: Vec<Vec<[i64; 2]>> = Vec::new();
    for _ in 0..10 {
        let mut queries = Vec::new();
        for _ in 0..30000 {
            let node = two(&mut seed) % n;
            let val = two(&mut seed) % 200001;
            queries.push([node, val]);
        }
        sets.push(queries);
    }
    let mut check: i64 = 0;
    for _ in 0..20 {
        for a in max_genetic_difference(&parents, &sets[(check % 10) as usize]) {
            check = (check * 31 + a + 1) % 1000000007;
        }
    }
    println!("20 calls: checksum {}", check);
}
