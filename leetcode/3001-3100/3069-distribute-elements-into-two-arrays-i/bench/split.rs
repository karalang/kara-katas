// LeetCode #3069 -- the bench twin of split.kara in Rust.

fn result_array(nums: &[i64]) -> Vec<i64> {
    let mut arr1 = vec![nums[0]];
    let mut arr2 = vec![nums[1]];
    for &v in nums.iter().skip(2) {
        if arr1.last().unwrap() > arr2.last().unwrap() {
            arr1.push(v);
        } else {
            arr2.push(v);
        }
    }
    arr1.extend(arr2);
    arr1
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let (count, size, rounds) = (20000, 50usize, 40usize);
    let mut seed = 3069;
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        let mut pool: Vec<i64> = (1..=100).collect();
        for i in (1..100usize).rev() {
            let j = (next_random(&mut seed) % (i as i64 + 1)) as usize;
            pool.swap(i, j);
        }
        pool.truncate(size);
        cases.push(pool);
    }
    let mut check: i64 = 0;
    for round in 0..rounds {
        for nums in cases.iter() {
            let result = result_array(nums);
            check = (check * 31 + result[round] * 100 + result[size - 1 - round]) % 1000000007;
        }
    }
    println!("{} arrays of {} values, {} rounds: checksum {}", count, size, rounds, check);
}
