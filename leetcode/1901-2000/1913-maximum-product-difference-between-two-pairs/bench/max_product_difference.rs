// LeetCode #1913: Maximum Product Difference Between Two Pairs --
// the bench in Rust: the ★ arm over 10000 calls, as max_product_difference.kara.

fn max_product_difference(nums: &[i64]) -> i64 {
    let (mut big1, mut big2) = (0i64, 0i64);
    let (mut small1, mut small2) = (i64::MAX, i64::MAX);
    for &x in nums.iter() {
        if x > big1 {
            big2 = big1;
            big1 = x;
        } else if x > big2 {
            big2 = x;
        }
        if x < small1 {
            small2 = small1;
            small1 = x;
        } else if x < small2 {
            small2 = x;
        }
    }
    big1 * big2 - small1 * small2
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1913;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..10000 {
            nums.push(1 + next_random(&mut seed) % 10000);
        }
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for i in 0..10000i64 {
        let best = max_product_difference(&lists[((check + i) % 20) as usize]);
        check = (check * 31 + best) % 1000000007;
    }
    println!("10000 calls: checksum {}", check);
}
