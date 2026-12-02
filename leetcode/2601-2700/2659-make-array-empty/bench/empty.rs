// LeetCode #2659: Make Array Empty -- the ★ arm in Rust, benched: the
// places sorted by their numbers, a trip round the array counted for
// every step backwards, and the same workload as empty.kara.

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn place(seed: &mut i64, n: i64) -> usize {
    let a = next_random(seed);
    let b = next_random(seed);
    ((a * 32768 + b) % n) as usize
}

fn count_operations_to_empty_array(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut order: Vec<usize> = (0..n).collect();
    order.sort_by_key(|&i| nums[i]);
    let mut ops = n as i64;
    for i in 1..n {
        if order[i] < order[i - 1] {
            ops += (n - i) as i64;
        }
    }
    ops
}

fn main() {
    let n = 200000i64;
    let mut seed = 2659i64;
    let mut nums: Vec<i64> = (0..n).map(|x| 7 * x - 100000).collect();
    for i in (1..n as usize).rev() {
        let j = place(&mut seed, i as i64 + 1);
        nums.swap(i, j);
    }
    let mut check: i64 = 0;
    for pass in 0..30i64 {
        for _ in 0..100 {
            let i = place(&mut seed, n);
            let j = place(&mut seed, n);
            nums.swap(i, j);
        }
        let answer = count_operations_to_empty_array(&nums);
        check = (check * 1009 + answer + pass) % 1000000007;
    }
    println!("30 passes over 200000 numbers: checksum {}", check);
}
