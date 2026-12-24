// LeetCode #1874 bench -- Rust: the star arm (sort ascending against
// descending, zip, sum) on 100 rounds of 20000 numbers from 1 to 100
// in each array, drawn from the LCG.
fn min_product_sum(nums1: &[i64], nums2: &[i64]) -> i64 {
    let mut a = nums1.to_vec();
    let mut b = nums2.to_vec();
    a.sort_unstable();
    b.sort_unstable_by(|x, y| y.cmp(x));
    a.iter().zip(b.iter()).map(|(x, y)| x * y).sum()
}

fn main() {
    let mut seed: i64 = 1874;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let mut draw = || {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            1 + (seed / 65536) % 100
        };
        let a: Vec<i64> = (0..20000).map(|_| draw()).collect();
        let b: Vec<i64> = (0..20000).map(|_| draw()).collect();
        let got = min_product_sum(&a, &b);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 rounds of 20000 numbers: checksum {}", check);
}
