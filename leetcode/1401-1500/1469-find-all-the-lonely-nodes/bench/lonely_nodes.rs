// LeetCode #1469 bench -- Rust: the star arm (DFS), same workload.
fn lonely_nodes(val: &[i64], left: &[i64], right: &[i64]) -> Vec<i64> {
    let mut out = Vec::new();
    let mut stack = vec![0i64];
    while let Some(node) = stack.pop() {
        let l = left[node as usize];
        let r = right[node as usize];
        if (l >= 0) != (r >= 0) {
            out.push(val[if l >= 0 { l } else { r } as usize]);
        }
        if l >= 0 { stack.push(l); }
        if r >= 0 { stack.push(r); }
    }
    out.sort();
    out
}
fn main() {
    let n = 100000i64;
    let left: Vec<i64> = (0..n).map(|i| if 2 * i + 1 < n { 2 * i + 1 } else { -1 }).collect();
    let right: Vec<i64> = (0..n).map(|i| if 2 * i + 2 < n { 2 * i + 2 } else { -1 }).collect();
    let mut seed: i64 = 1469;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut val = Vec::with_capacity(n as usize);
        for _ in 0..n {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            val.push((seed / 65536) % 1000);
        }
        let got = lonely_nodes(&val, &left, &right);
        check = (check * 131 + got.len() as i64 * 100000 + got.iter().sum::<i64>()) % 1000000007;
    }
    println!("200 rounds of 100000 nodes: checksum {}", check);
}
