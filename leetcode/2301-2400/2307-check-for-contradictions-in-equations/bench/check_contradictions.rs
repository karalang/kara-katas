// LeetCode #2307 bench -- Rust: the star arm (weighted union-find
// over a HashMap<String, usize> of variable ids, weight[x] =
// x / parent[x], path compression in find) on 20000 random cases
// from the LCG: 2..9 variables, 0..15 equations, values from
// powers of two.
use std::collections::HashMap;

fn find(parent: &mut [usize], weight: &mut [f64], x: usize) -> (usize, f64) {
    let mut path: Vec<usize> = Vec::new();
    let mut cur = x;
    while parent[cur] != cur {
        path.push(cur);
        cur = parent[cur];
    }
    let root = cur;
    let mut total = 1.0;
    for &node in &path {
        total *= weight[node];
    }
    let mut prefix = 1.0;
    for &node in &path {
        let w = weight[node];
        weight[node] = total / prefix;
        prefix *= w;
        parent[node] = root;
    }
    (root, total)
}

fn check_contradictions(equations: &[(String, String)], values: &[f64]) -> bool {
    let mut ids: HashMap<String, usize> = HashMap::new();
    let mut parent: Vec<usize> = Vec::new();
    let mut weight: Vec<f64> = Vec::new();
    for (i, (a_name, b_name)) in equations.iter().enumerate() {
        for name in [a_name, b_name] {
            if !ids.contains_key(name) {
                ids.insert(name.clone(), parent.len());
                parent.push(parent.len());
                weight.push(1.0);
            }
        }
        let (root_a, pot_a) = find(&mut parent, &mut weight, ids[a_name]);
        let (root_b, pot_b) = find(&mut parent, &mut weight, ids[b_name]);
        if root_a == root_b {
            if ((pot_a / pot_b) / values[i] - 1.0).abs() > 0.00001 {
                return true;
            }
        } else {
            parent[root_a] = root_b;
            weight[root_a] = values[i] * pot_b / pot_a;
        }
    }
    false
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let table = [0.25, 0.5, 1.0, 2.0, 4.0];
    let mut seed: i64 = 2307;
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let n = 2 + next_random(&mut seed) % 8;
        let m = next_random(&mut seed) % 16;
        let mut equations: Vec<(String, String)> = Vec::new();
        let mut values: Vec<f64> = Vec::new();
        for _ in 0..m {
            let a = next_random(&mut seed) % n;
            let b = next_random(&mut seed) % n;
            equations.push((format!("v{}", a), format!("v{}", b)));
            values.push(table[(next_random(&mut seed) % 5) as usize]);
        }
        let got = if check_contradictions(&equations, &values) { 1 } else { 0 };
        check = (check * 131 + got) % 1000000007;
    }
    println!("20000 random cases: checksum {}", check);
}
