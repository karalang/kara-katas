// LeetCode #3379 -- the bench in Rust, the ★ arm: each place reads the
// value as many places away as its own value says, the array wrapping
// around; that place is i plus the value taken modulo n into 0..n, which
// `rem_euclid` gives.

fn construct_transformed_array(nums: &Vec<i64>) -> Vec<i64> {
    let n = nums.len() as i64;
    (0..n).map(|i| nums[(i + nums[i as usize]).rem_euclid(n) as usize]).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 100 values from -100 to 100, the constraints' most, drawn once; then
    // 800000 rounds, the r-th drawing one value anew and transforming the
    // array again, its values summed
    let mut seed: i64 = 3379;
    let mut nums: Vec<i64> = (0..100).map(|_| next_random(&mut seed) % 201 - 100).collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..800000usize {
        nums[r % 100] = next_random(&mut seed) % 201 - 100;
        let result = construct_transformed_array(&nums);
        let got: i64 = result.iter().sum();
        total += got;
        check = (check * 31 + got + 10001) % 1000000007;
    }
    println!("800000 rounds over 100 values: sum {}, checksum {}", total, check);
}
