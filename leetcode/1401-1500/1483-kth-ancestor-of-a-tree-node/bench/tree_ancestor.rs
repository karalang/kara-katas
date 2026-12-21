// LeetCode #1483 bench -- Rust: the star arm, binary lifting.
// up[j][i] is the 2^j-th ancestor of i (or -1), built level by level;
// a query walks the bits of k.
struct TreeAncestor { up: Vec<Vec<i32>>, log: usize }
impl TreeAncestor {
    fn new(n: i32, parent: Vec<i32>) -> Self {
        let mut log = 1usize;
        while (1i64 << log) <= n as i64 { log += 1; }
        let mut up = vec![parent];
        for j in 1..log {
            let prev = &up[j - 1];
            up.push((0..n as usize).map(|i| { let m = prev[i]; if m == -1 { -1 } else { prev[m as usize] } }).collect());
        }
        TreeAncestor { up, log }
    }
    fn get_kth_ancestor(&self, node: i32, k: i32) -> i32 {
        let mut cur = node; let mut kk = k; let mut bit = 0usize;
        while kk > 0 && cur != -1 {
            if kk % 2 == 1 { cur = if bit < self.log { self.up[bit][cur as usize] } else { -1 }; }
            kk /= 2; bit += 1;
        }
        cur
    }
}

fn main() {
    let mut seed: i64 = 1483;
    let mut next = move || { seed = (seed * 1103515245 + 12345) % 2147483648; seed / 65536 };
    let mut parent: Vec<i32> = vec![-1];
    for i in 1..200000i64 { parent.push((i - 1 - next() % 3).max(0) as i32); }
    let anc = TreeAncestor::new(200000, parent);
    let mut check: i64 = 0;
    for _ in 0..1000000 {
        let node = (next() % 200000) as i32;
        let k = (next() % 200000) as i32;
        check = (check * 131 + anc.get_kth_ancestor(node, k) as i64 + 1) % 1000000007;
    }
    println!("200000 nodes, 1000000 queries: checksum {}", check);
}
