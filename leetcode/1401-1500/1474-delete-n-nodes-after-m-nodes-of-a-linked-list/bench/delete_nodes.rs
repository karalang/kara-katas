// LeetCode #1474 bench -- Rust: the star arm (index walk), same workload.
fn delete_nodes(head: &[i64], m: i64, n: i64) -> Vec<i64> {
    let mut out = Vec::new();
    let mut i = 0i64;
    while i < head.len() as i64 {
        for _ in 0..m {
            if i < head.len() as i64 {
                out.push(head[i as usize]);
                i += 1;
            }
        }
        i += n;
    }
    out
}
fn main() {
    let mut seed: i64 = 1474;
    let mut check: i64 = 0;
    for _ in 0..200 {
        let mut head = Vec::with_capacity(100000);
        for _ in 0..100000 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            head.push((seed / 65536) % 1000);
        }
        let got = delete_nodes(&head, 3, 7);
        check = (check * 131 + got.len() as i64 * 100000 + got.iter().sum::<i64>() % 100000) % 1000000007;
    }
    println!("200 rounds of 100000 nodes: checksum {}", check);
}
