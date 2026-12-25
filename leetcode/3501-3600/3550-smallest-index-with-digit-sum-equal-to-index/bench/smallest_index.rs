// LeetCode #3550 bench -- Rust: the
// star arm (enumerated iterator,
// `position` of the first index whose
// value's digit sum equals it, else
// -1) on 60000 arrays of length 100
// generated in the loop from the LCG
// (seed 3550). Each case draws a kind
// first, then 100 values in 0..1000;
// a value in the first 28 positions
// that would match its index is
// bumped by one (mod 1001), so the
// first 28 positions never match, and
// indices past 27 never can (digit
// sums are at most 27). When the kind
// draw is 0 mod 10 a 999 is planted
// at index 27, the latest possible
// match; the other nine cases in ten
// scan the whole array and answer -1.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got + 2) % 1000000007.

fn digit_sum(x: i64) -> i64 {
    let mut x = x;
    let mut total: i64 = 0;
    while x > 0 {
        total += x % 10;
        x /= 10;
    }
    total
}

fn smallest_index(nums: &Vec<i64>) -> i64 {
    nums.iter()
        .enumerate()
        .position(|(i, x)| digit_sum(*x) == i as i64)
        .map(|i| i as i64)
        .unwrap_or(-1)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3550;
    let mut check: i64 = 0;
    for _case in 0..60000 {
        let kind = next_random(&mut seed) % 10;
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..100 {
            let mut v = next_random(&mut seed)
                % 1001;
            if i < 28 && digit_sum(v) == i {
                v = (v + 1) % 1001;
            }
            nums.push(v);
        }
        if kind == 0 {
            nums[27] = 999;
        }
        let got = smallest_index(&nums);
        check = (check * 131 + got + 2)
            % 1000000007;
    }
    println!("60000 cases: checksum {}", check);
}
