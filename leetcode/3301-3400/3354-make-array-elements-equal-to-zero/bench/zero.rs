// LeetCode #3354 -- the bench in Rust, the ★ arm: one pass with the sum
// to the left of each place and the total; a 0 gives 2 when its sides
// are equal and 1 when they differ by one.

fn count_valid_selections(nums: &Vec<i64>) -> i64 {
    let total: i64 = nums.iter().sum();
    let mut left = 0;
    let mut count = 0;
    for &x in nums {
        if x == 0 {
            count += match left - (total - left) {
                0 => 2,
                1 | -1 => 1,
                _ => 0,
            };
        }
        left += x;
    }
    count
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 1000 arrays of 100 values, the constraints' most, from 0 to 2, drawn
    // once; then 900 rounds, each setting one place in every array to a
    // new value and answering every array again
    let mut seed: i64 = 3354;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..1000 {
        let nums: Vec<i64> = (0..100).map(|_| next_random(&mut seed) % 3).collect();
        arrays.push(nums);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for r in 0..900usize {
        for j in 0..arrays.len() {
            arrays[j][(r * 37 + j) % 100] = ((r + j) % 3) as i64;
            let got = count_valid_selections(&arrays[j]);
            total += got;
            check = (check * 31 + got) % 1000000007;
        }
    }
    println!("900 rounds over 1000 arrays of 100 values: sum {}, checksum {}", total, check);
}
