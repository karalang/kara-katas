// LeetCode #3424 bench -- Rust: the star arm (the
// in-place zip sum against k plus the sorted zip
// sum) on 100 queries from the LCG, each two arrays
// of 20000 values in -100000..100000 with k drawn
// first per query as (draw % 2001) * 1000000, so
// both regimes occur. The checksum folds in each
// answer. Generation is inside the timed region.

fn min_cost(arr: &[i64], brr: &[i64], k: i64) -> i64 {
    let inplace: i64 = arr
        .iter()
        .zip(brr.iter())
        .map(|(a, b)| (a - b).abs())
        .sum();
    let mut a = arr.to_vec();
    let mut b = brr.to_vec();
    a.sort();
    b.sort();
    let sorted: i64 = a
        .iter()
        .zip(b.iter())
        .map(|(x, y)| (x - y).abs())
        .sum();
    inplace.min(k + sorted)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3424;
    let mut check: i64 = 0;
    for _q in 0..100 {
        let k = (next_random(&mut seed) % 2001) * 1000000;
        let mut arr: Vec<i64> = Vec::new();
        for _v in 0..20000 {
            arr.push(next_random(&mut seed) % 200001 - 100000);
        }
        let mut brr: Vec<i64> = Vec::new();
        for _v in 0..20000 {
            brr.push(next_random(&mut seed) % 200001 - 100000);
        }
        let got = min_cost(&arr, &brr, k);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 queries: checksum {}", check);
}
