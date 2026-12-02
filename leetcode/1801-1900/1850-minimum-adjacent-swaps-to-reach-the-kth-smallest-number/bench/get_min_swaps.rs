// LeetCode #1850: Minimum Adjacent Swaps to Reach the Kth Smallest Number
// -- the bench in Rust: the ★ arm over 5 * 10^4 calls on ten strings of 1000
// random digits, built once, each call's string and k, from 1 to 1000,
// drawn from the checksum so far. Each call is handed a `&str` of the
// string, not a copy.

fn next_permutation(digits: &mut [char]) {
    let n = digits.len();
    let mut i = n - 2;
    while digits[i] >= digits[i + 1] {
        i -= 1;
    }
    let mut j = n - 1;
    while digits[j] <= digits[i] {
        j -= 1;
    }
    digits.swap(i, j);
    digits[i + 1..].reverse();
}

fn get_min_swaps(num: &str, k: i64) -> i64 {
    let start: Vec<char> = num.chars().collect();
    let mut target = start.clone();
    for _ in 0..k {
        next_permutation(&mut target);
    }
    let mut current = start;
    let mut swaps = 0;
    for i in 0..current.len() {
        let mut j = i;
        while current[j] != target[i] {
            j += 1;
        }
        while j > i {
            current.swap(j, j - 1);
            j -= 1;
            swaps += 1;
        }
    }
    swaps
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1850;
    let nums: Vec<String> = (0..10)
        .map(|_| (0..1000).map(|_| char::from_digit((next_random(&mut seed) % 10) as u32, 10).unwrap()).collect())
        .collect();
    let mut check: i64 = 0;
    for call in 0..50000i64 {
        let k = 1 + (check + call) % 1000;
        check = (check * 31 + get_min_swaps(&nums[((check * 7 + call) % 10) as usize], k)) % 1000000007;
    }
    println!("50000 calls: checksum {}", check);
}
