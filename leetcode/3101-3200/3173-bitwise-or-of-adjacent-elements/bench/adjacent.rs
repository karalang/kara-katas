// Mirror of adjacent.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn or_array(nums: &[i64]) -> Vec<i64> {
    let mut answer: Vec<i64> = Vec::new();
    for i in 0..nums.len() - 1 {
        answer.push(nums[i] | nums[i + 1]);
    }
    answer
}

fn main() {
    let mut seed: i64 = 3173;
    let arrays: Vec<Vec<i64>> = (0..40000)
        .map(|_| (0..100).map(|_| next_random(&mut seed) % 101).collect())
        .collect();
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..6 {
        for nums in arrays.iter() {
            for &v in or_array(nums).iter() {
                total += v;
                check = (check * 31 + v) % 1000000007;
            }
        }
    }
    println!("40000 arrays of 100 values, 6 rounds: ORs sum {}, checksum {}", total, check);
}
