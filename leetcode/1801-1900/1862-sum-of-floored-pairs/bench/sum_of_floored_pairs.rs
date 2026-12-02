// LeetCode #1862: Sum of Floored Pairs -- the bench in Rust: the ★ arm over
// 60 calls on 10 lists of 10^5 numbers up to 10^5, built once, each call's
// list drawn from the checksum so far. Each call is handed a borrow of the
// list, not a copy.

fn sum_of_floored_pairs(nums: &[i64]) -> i64 {
    let top = *nums.iter().max().unwrap();
    let mut count = vec![0i64; (top + 1) as usize];
    for &x in nums {
        count[x as usize] += 1;
    }
    let mut below = vec![0i64; (top + 2) as usize];
    for v in 0..=top as usize {
        below[v + 1] = below[v] + count[v];
    }
    let mut total = 0i64;
    for d in 1..=top {
        if count[d as usize] == 0 {
            continue;
        }
        let mut k = 1;
        while k * d <= top {
            let hi = (k * d + d).min(top + 1);
            total = (total + count[d as usize] * k % 1000000007 * (below[hi as usize] - below[(k * d) as usize])) % 1000000007;
            k += 1;
        }
    }
    total
}

static mut SEED: i64 = 1862;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn wide_random() -> i64 {
    let high = next_random();
    high * 32768 + next_random()
}

fn main() {
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        lists.push((0..100000).map(|_| 1 + wide_random() % 100000).collect());
    }
    let mut check: i64 = 0;
    for call in 0..60i64 {
        check = (check * 31 + sum_of_floored_pairs(&lists[((check * 7 + call) % 10) as usize])) % 1000000007;
    }
    println!("60 calls: checksum {}", check);
}
