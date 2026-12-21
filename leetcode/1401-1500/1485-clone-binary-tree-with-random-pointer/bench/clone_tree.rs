// LeetCode #1485 bench -- Rust: the star arm (HashMap clone), same workload.
use std::collections::HashMap;
fn clone_tree(val: &[i64], left: &[i64], right: &[i64], random: &[i64]) -> Vec<i64> {
    let n = val.len();
    let mut map: HashMap<i64, i64> = HashMap::new();
    let mut cval: Vec<i64> = Vec::new();
    let mut stack = vec![0i64];
    while let Some(node) = stack.pop() {
        map.insert(node, cval.len() as i64);
        cval.push(val[node as usize]);
        if right[node as usize] >= 0 { stack.push(right[node as usize]); }
        if left[node as usize] >= 0 { stack.push(left[node as usize]); }
    }
    let mut cleft = vec![-1i64; n];
    let mut cright = vec![-1i64; n];
    let mut crandom = vec![-1i64; n];
    let mut clone_of = vec![-1i64; n];
    for i in 0..n {
        let c = map[&(i as i64)];
        clone_of[i] = c;
        if left[i] >= 0 { cleft[c as usize] = map[&left[i]]; }
        if right[i] >= 0 { cright[c as usize] = map[&right[i]]; }
        if random[i] >= 0 { crandom[c as usize] = map[&random[i]]; }
    }
    let mut inv = vec![-1i64; n];
    for i in 0..n { inv[clone_of[i] as usize] = i as i64; }
    let mut out = Vec::with_capacity(4 * n);
    for i in 0..n {
        let c = clone_of[i] as usize;
        out.push(cval[c]);
        out.push(if cleft[c] >= 0 { inv[cleft[c] as usize] } else { -1 });
        out.push(if cright[c] >= 0 { inv[cright[c] as usize] } else { -1 });
        out.push(if crandom[c] >= 0 { inv[crandom[c] as usize] } else { -1 });
    }
    out
}
fn main() {
    let n = 100000i64;
    let left: Vec<i64> = (0..n).map(|i| if 2 * i + 1 < n { 2 * i + 1 } else { -1 }).collect();
    let right: Vec<i64> = (0..n).map(|i| if 2 * i + 2 < n { 2 * i + 2 } else { -1 }).collect();
    let mut seed: i64 = 1485;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut val = Vec::with_capacity(n as usize);
        for _ in 0..n { seed = (seed * 1103515245 + 12345) % 2147483648; val.push((seed / 65536) % 1000); }
        let mut random = Vec::with_capacity(n as usize);
        for _ in 0..n { seed = (seed * 1103515245 + 12345) % 2147483648; random.push((seed / 65536) % (n + 1) - 1); }
        let got = clone_tree(&val, &left, &right, &random);
        for x in got { check = (check * 131 + x + 100) % 1000000007; }
    }
    println!("200 rounds of 100000 nodes: checksum {}", check);
}
