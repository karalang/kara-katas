// LeetCode #3159 -- the ★ arm in Rust: the indices that hold x listed
// once, in order, and the q-th occurrence read as entry q - 1, or -1 when
// the list is shorter.

fn occurrences_of_element(nums: &[i64], queries: &[i64], x: i64) -> Vec<i64> {
    let mut at: Vec<i64> = Vec::new();
    for (i, &v) in nums.iter().enumerate() {
        if v == x {
            at.push(i as i64);
        }
    }
    queries
        .iter()
        .map(|&q| if q <= at.len() as i64 { at[(q - 1) as usize] } else { -1 })
        .collect()
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn draw(top: i64, seed: &mut i64) -> i64 {
    let a = next_random(seed);
    let b = next_random(seed);
    (a * 32768 + b) % top
}

fn main() {
    let mut seed = 3159i64;
    let mut cases: Vec<(Vec<i64>, Vec<i64>)> = Vec::new();
    for &(top, reach) in [(2i64, 100000i64), (10, 11000), (100, 1100), (10000, 100)].iter() {
        let nums: Vec<i64> = (0..100000).map(|_| 1 + draw(top, &mut seed)).collect();
        let queries: Vec<i64> = (0..100000).map(|_| 1 + draw(reach, &mut seed)).collect();
        cases.push((nums, queries));
    }
    let mut found = 0i64;
    let mut check = 0i64;
    for _ in 0..60 {
        for (nums, queries) in cases.iter() {
            for &a in occurrences_of_element(nums, queries, 1).iter() {
                if a >= 0 {
                    found += 1;
                }
                check = (check * 31 + a + 1) % 1000000007;
            }
        }
    }
    println!("4 arrays of 100000 values with 100000 queries, 60 rounds: {} found, checksum {}", found, check);
}
