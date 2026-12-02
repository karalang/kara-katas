// Mirror of pairs.kara's bench (the ★ arm).

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn value(top: i64, seed: &mut i64) -> i64 {
    let hi = next_random(seed);
    let lo = next_random(seed);
    1 + (hi * 32768 + lo) % top
}

fn number_of_pairs(nums1: &[i64], nums2: &[i64], k: i64) -> i64 {
    let top = nums1.iter().map(|a| a / k).max().unwrap();
    let mut quotients = vec![0i64; (top + 1) as usize];
    for &a in nums1 {
        if a % k == 0 {
            quotients[(a / k) as usize] += 1;
        }
    }
    let mut copies = vec![0i64; (top + 1) as usize];
    for &b in nums2 {
        if b <= top {
            copies[b as usize] += 1;
        }
    }
    let mut good = 0;
    for b in 1..=top {
        if copies[b as usize] == 0 {
            continue;
        }
        let mut multiple = b;
        while multiple <= top {
            good += copies[b as usize] * quotients[multiple as usize];
            multiple += b;
        }
    }
    good
}

fn main() {
    let mut seed: i64 = 3164;
    let tops = [1000000, 100000, 10000, 1000, 100];
    let mut cases: Vec<(Vec<i64>, Vec<i64>, i64)> = Vec::new();
    for c in 0..10 {
        let nums1: Vec<i64> = (0..100000).map(|_| value(1000000, &mut seed)).collect();
        let nums2: Vec<i64> = (0..100000).map(|_| value(tops[c % 5], &mut seed)).collect();
        cases.push((nums1, nums2, 1 + (c % 2) as i64));
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for (nums1, nums2, k) in cases.iter() {
        let pairs = number_of_pairs(nums1, nums2, *k);
        total += pairs;
        check = (check * 31 + pairs) % 1000000007;
    }
    println!("10 cases of 100000 and 100000 values: {} good pairs, checksum {}", total, check);
}
