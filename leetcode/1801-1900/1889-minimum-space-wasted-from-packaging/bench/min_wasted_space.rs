// LeetCode #1889: Minimum Space Wasted From Packaging -- the bench in Rust:
// the same ★ algorithm and workload as min_wasted_space.kara.

fn min_wasted_space(packages: &[i64], boxes: &[Vec<i64>]) -> i64 {
    let mut p = packages.to_vec();
    p.sort_unstable();
    let total: i64 = p.iter().sum();
    let largest = p[p.len() - 1];
    let mut best = -1i64;
    for supplier in boxes {
        let mut b = supplier.clone();
        b.sort_unstable();
        if b[b.len() - 1] < largest {
            continue;
        }
        let mut space = 0i64;
        let mut packed = 0usize;
        for &size in &b {
            let upto = p.partition_point(|&x| x <= size);
            space += size * (upto - packed) as i64;
            packed = upto;
        }
        if best < 0 || space < best {
            best = space;
        }
    }
    if best < 0 { -1 } else { (best - total) % 1000000007 }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1889i64;
    let mut cases: Vec<(Vec<i64>, Vec<Vec<i64>>)> = Vec::new();
    for _ in 0..10 {
        let p: Vec<i64> = (0..100000).map(|_| 1 + next_random(&mut seed) % 100000).collect();
        let b: Vec<Vec<i64>> = (0..1000)
            .map(|_| (0..100).map(|_| 1 + next_random(&mut seed) % 100000).collect())
            .collect();
        cases.push((p, b));
    }
    let mut check: i64 = 0;
    for call in 0..100i64 {
        let (p, b) = &cases[((check * 7 + call) % 10) as usize];
        check = (check * 31 + min_wasted_space(p, b) + 1) % 1000000007;
    }
    println!("100 calls: checksum {}", check);
}
