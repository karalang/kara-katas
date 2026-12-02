// LeetCode #2605: Form Smallest Number From Two Digit Arrays -- the ★
// arm in Rust, benched: the same masks and the same workload as
// digits.kara.

fn mask_of(digits: &[i64]) -> i64 {
    let mut mask = 0;
    for &d in digits {
        mask |= 1 << d;
    }
    mask
}

fn lowest_digit(mask: i64) -> i64 {
    let mut d = 1;
    while (mask >> d) & 1 == 0 {
        d += 1;
    }
    d
}

fn min_number(nums1: &[i64], nums2: &[i64]) -> i64 {
    let (a, b) = (mask_of(nums1), mask_of(nums2));
    if a & b != 0 {
        return lowest_digit(a & b);
    }
    let (x, y) = (lowest_digit(a), lowest_digit(b));
    x.min(y) * 10 + x.max(y)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 2605i64;
    let mut pool: Vec<Vec<i64>> = Vec::new();
    for _ in 0..4096 {
        let mut list: Vec<i64> = Vec::new();
        for d in 1..10 {
            if next_random(&mut seed) % 3 == 0 {
                let at = (next_random(&mut seed) % (list.len() as i64 + 1)) as usize;
                list.insert(at, d);
            }
        }
        if list.is_empty() {
            list.push(next_random(&mut seed) % 9 + 1);
        }
        pool.push(list);
    }
    let mut check = 0i64;
    for pass in 0..10000000i64 {
        let i = (next_random(&mut seed) % 4096) as usize;
        let j = (next_random(&mut seed) % 4096) as usize;
        check = (check * 31 + min_number(&pool[i], &pool[j]) + pass) % 1000000007;
    }
    println!("10000000 passes over 4096 digit lists: checksum {}", check);
}
