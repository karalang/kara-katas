// LeetCode #3480 bench -- Rust: the star arm (bucket
// normalised pairs by smaller end, sweep the left end
// right to left maintaining the smallest and second-
// smallest larger ends, base count plus the largest
// per-pair removal credit) on 50 random instances of
// n = 30000 with m = 60000 = 2n pairs from the LCG
// (each pair two distinct values in 1..n: a drawn
// first, then b in 1..n-1 shifted past a). The
// checksum folds in each answer.

fn max_subarrays(n: i64, conflicting_pairs: &[Vec<i64>]) -> i64 {
    let m = conflicting_pairs.len();
    let mut buckets: Vec<Vec<(i64, i64)>> = vec![Vec::new(); (n + 2) as usize];
    for id in 0..m {
        let x = conflicting_pairs[id][0];
        let y = conflicting_pairs[id][1];
        buckets[x.min(y) as usize].push((x.max(y), id as i64));
    }
    let mut credit: Vec<i64> = vec![0; m];
    let mut b1 = n + 1;
    let mut b2 = n + 1;
    let mut id1: i64 = -1;
    let mut base: i64 = 0;
    for l in (1..=n).rev() {
        for &(b, id) in &buckets[l as usize] {
            if b < b1 {
                b2 = b1;
                b1 = b;
                id1 = id;
            } else if b < b2 {
                b2 = b;
            }
        }
        base += b1.min(n + 1) - l;
        if id1 >= 0 {
            credit[id1 as usize] += b2.min(n + 1) - b1.min(n + 1);
        }
    }
    base + credit.iter().max().copied().unwrap_or(0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3480;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let mut pairs: Vec<Vec<i64>> = Vec::new();
        for _i in 0..60000 {
            let a = 1 + next_random(&mut seed) % 30000;
            let mut b = 1 + next_random(&mut seed) % 29999;
            if b >= a {
                b += 1;
            }
            pairs.push(vec![a, b]);
        }
        check = (check * 131 + max_subarrays(30000, &pairs)) % 1000000007;
    }
    println!("50 random cases: checksum {}", check);
}
