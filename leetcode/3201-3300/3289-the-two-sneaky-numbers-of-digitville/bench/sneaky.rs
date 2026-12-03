// LeetCode #3289 -- the bench, in Rust, the same as sneaky.kara: a count
// for every value from 0 to n - 1, taken in one pass; the two values
// counted twice are the answer, in rising order.

fn get_sneaky_numbers(nums: &Vec<i64>) -> Vec<i64> {
    let n = nums.len() - 2;
    let mut count = vec![0i64; n];
    for &x in nums.iter() {
        count[x as usize] += 1;
    }
    (0..n as i64).filter(|&v| count[v as usize] == 2).collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn sneaky_of(n: i64, seed: &mut i64) -> Vec<i64> {
    let mut nums: Vec<i64> = (0..n).collect();
    let a = next_random(seed) % n;
    let mut b = next_random(seed) % n;
    while b == a {
        b = next_random(seed) % n;
    }
    nums.push(a);
    nums.push(b);
    for i in (1..nums.len()).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        nums.swap(i, j);
    }
    nums
}

fn main() {
    // 150000 arrays with n = 100, the constraints' most, all drawn
    // before any is answered
    let mut seed = 3289i64;
    let arrays: Vec<Vec<i64>> = (0..150000).map(|_| sneaky_of(100, &mut seed)).collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for nums in arrays.iter() {
        let mut pair = get_sneaky_numbers(nums);
        pair.sort();
        total += pair[0] + pair[1];
        check = (check * 31 + pair[0] * 101 + pair[1]) % 1000000007;
    }
    println!("150000 arrays of 102 values: value sum {}, checksum {}", total, check);
}
