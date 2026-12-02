// LeetCode #2600: K Items With the Maximum Sum -- the ★ arm in Rust,
// benched: the same closed form and the same workload as items.kara.

fn k_items_with_maximum_sum(ones: i64, zeros: i64, _negs: i64, k: i64) -> i64 {
    k.min(ones) - (k - ones - zeros).max(0)
}

fn main() {
    let mut check: i64 = 0;
    for sweep in 0..600i64 {
        for ones in 0..51i64 {
            for zeros in 0..51i64 {
                for negs in 0..51i64 {
                    let k = (ones * 7 + zeros * 3 + negs + sweep) % (ones + zeros + negs + 1);
                    check = (check * 31 + k_items_with_maximum_sum(ones, zeros, negs, k) + 100 + sweep) % 1000000007;
                }
            }
        }
    }
    println!("600 sweeps over 132651 bags: checksum {}", check);
}
