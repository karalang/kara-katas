// Bench for LeetCode #3587: the star arm on 20
// cases of n = 100000 (the constraint
// ceiling), generated in the loop from the LCG
// (seed 3587, continuing across cases). Each
// case is a uniformly shuffled balanced parity
// sequence -- exactly 50000 evens and 50000
// odds, so both alternating patterns are
// feasible and the displacement sums are large
// (answers around 10^7) -- built by drawing a
// parity per position and forcing the other
// parity once one side runs out. Values are
// distinct: evens are 2, 4, 6, ... and odds
// 1, 3, 5, ... in order of appearance.
// Generation is inside the timed region for
// every implementation. The sink folds every
// answer as check = (check * 131 + (got + 1) %
// 1000000007) % 1000000007 and prints "20
// cases: checksum N".

fn min_swaps_parity(nums: &[i64]) -> i64 {
    let n = nums.len() as i64;
    let mut k: i64 = 0;
    let mut sum_even_first: i64 = 0;
    let mut sum_odd_first: i64 = 0;
    for (i, &x) in nums.iter().enumerate() {
        let i = i as i64;
        if x % 2 == 0 {
            sum_even_first += (i - 2 * k).abs();
            sum_odd_first += (i - (2 * k + 1)).abs();
            k += 1;
        }
    }
    let mut ans: i64 = -1;
    if k == (n + 1) / 2 {
        ans = sum_even_first;
    }
    if k == n / 2 {
        if ans == -1 || sum_odd_first < ans {
            ans = sum_odd_first;
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3587;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        let mut evens_left: i64 = 50000;
        let mut odds_left: i64 = 50000;
        let mut ev: i64 = 0;
        let mut od: i64 = 0;
        for _i in 0..100000 {
            let r = next_random(&mut seed);
            let mut take_even = r % 2 == 0;
            if evens_left == 0 {
                take_even = false;
            }
            if odds_left == 0 {
                take_even = true;
            }
            if take_even {
                ev += 1;
                nums.push(2 * ev);
                evens_left -= 1;
            } else {
                od += 1;
                nums.push(2 * od - 1);
                odds_left -= 1;
            }
        }
        let got = min_swaps_parity(&nums);
        check = (check * 131 + (got + 1) % 1000000007)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
