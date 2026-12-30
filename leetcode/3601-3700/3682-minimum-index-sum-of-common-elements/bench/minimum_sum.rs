// Bench for LeetCode #3682: the star arm on
// 20 cases generated in the loop. Each case
// is two arrays of 100000 -- the length
// ceiling -- drawn from the 20001 values
// -10000..10000 by the LCG seeded 3682,
// state = (state * 1103515245 + 12345) %
// 2147483648, continuing across cases and
// across the two arrays, one step per
// element giving (state / 65536) % 20001 -
// 10000. About 19900 distinct values land
// in nums2's first-index map and nearly
// every nums1 element finds its value
// there, so both the map build and the
// lookup scan run hot; the answers land
// between 38 and 299. Generation is inside
// the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + ans + 1)
// % 1000000007 and prints "20 cases:
// checksum N".

use std::collections::HashMap;

fn minimum_sum(nums1: &[i64], nums2: &[i64]) -> i64 {
    let mut first: HashMap<i64, i64> =
        HashMap::new();
    for (j, x) in nums2.iter().enumerate() {
        if !first.contains_key(x) {
            first.insert(*x, j as i64);
        }
    }
    let mut best: Option<i64> = None;
    for (i, x) in nums1.iter().enumerate() {
        if let Some(j) = first.get(x) {
            let cand = i as i64 + j;
            best = Some(
                best.unwrap_or(cand).min(cand));
        }
    }
    best.unwrap_or(-1)
}

fn main() {
    let mut state: i64 = 3682;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut nums1: Vec<i64> = Vec::new();
        let mut nums2: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums1.push((state / 65536)
                % 20001 - 10000);
        }
        for _i in 0..100000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums2.push((state / 65536)
                % 20001 - 10000);
        }
        let ans = minimum_sum(&nums1, &nums2);
        check = (check * 131 + ans + 1)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
