// LeetCode #3158 -- the ★ arm in Rust: a count for each value from 1 to
// 50, every value counted twice folded into the xor.

fn duplicate_numbers_xor(nums: &[i64]) -> i64 {
    let mut count = [0i64; 51];
    for &x in nums.iter() {
        count[x as usize] += 1;
    }
    let mut xor = 0;
    for v in 1..=50i64 {
        if count[v as usize] == 2 {
            xor ^= v;
        }
    }
    xor
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> Vec<i64> {
    let mut nums: Vec<i64> = Vec::new();
    for v in 1..=top {
        let copies = next_random(seed) % 3;
        if nums.len() as i64 + copies <= 50 {
            for _ in 0..copies {
                nums.push(v);
            }
        }
    }
    if nums.is_empty() {
        nums.push(1 + next_random(seed) % top);
    }
    for i in (1..nums.len()).rev() {
        let j = (next_random(seed) % (i as i64 + 1)) as usize;
        nums.swap(i, j);
    }
    nums
}

fn main() {
    let mut seed = 3158i64;
    let cases: Vec<Vec<i64>> = (0..50000).map(|_| draw(50, &mut seed)).collect();
    let mut total = 0i64;
    let mut check = 0i64;
    for _ in 0..16 {
        for nums in cases.iter() {
            let x = duplicate_numbers_xor(nums);
            total += x;
            check = (check * 31 + x) % 1000000007;
        }
    }
    println!("50000 arrays of up to 50 values, 16 rounds: xor sum {}, checksum {}", total, check);
}
