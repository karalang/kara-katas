// LeetCode #3318 -- the bench, in Rust, the same as xsum.kara: each
// window on its own, a count for each value from 1 to 50, the values
// that occur sorted by count and then by value, both falling, and the
// first x of them summed as value times count.

fn find_x_sum(nums: &Vec<i64>, k: i64, x: i64) -> Vec<i64> {
    let k = k as usize;
    let mut sums: Vec<i64> = Vec::new();
    for start in 0..nums.len() - k + 1 {
        let mut count = vec![0i64; 51];
        for i in start..start + k {
            count[nums[i] as usize] += 1;
        }
        let mut present: Vec<(i64, i64)> = (1..51i64).filter(|&v| count[v as usize] > 0).map(|v| (count[v as usize], v)).collect();
        present.sort();
        present.reverse();
        sums.push(present.iter().take(x as usize).map(|&(c, v)| c * v).sum());
    }
    sums
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    // 50000 arrays of 50 numbers, the constraints' most, each from 1 to a
    // top drawn from 1 to 50, with k from 1 to 50 and x from 1 to k, all
    // drawn before any is answered
    let mut seed = 3318i64;
    let mut cases: Vec<(Vec<i64>, i64, i64)> = Vec::new();
    for _ in 0..50000 {
        let top = 1 + next_random(&mut seed) % 50;
        let nums: Vec<i64> = (0..50).map(|_| 1 + next_random(&mut seed) % top).collect();
        let k = 1 + next_random(&mut seed) % 50;
        let x = 1 + next_random(&mut seed) % k;
        cases.push((nums, k, x));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (nums, k, x) in cases.iter() {
        for &s in find_x_sum(nums, *k, *x).iter() {
            total += s;
            check = (check * 31 + s) % 1000000007;
        }
    }
    println!("{} arrays of 50 numbers: sum {}, checksum {}", cases.len(), total, check);
}
