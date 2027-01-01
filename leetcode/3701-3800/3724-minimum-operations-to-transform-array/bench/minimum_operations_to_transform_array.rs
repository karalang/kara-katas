// Bench for LeetCode #3724: the star
// arm on 300 cases generated in the
// loop, each nums1 of 1000 values in
// 1..100000 then nums2 of 1001 values
// in 1..100000, from the LCG seeded
// 3724 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Each case runs the one-pass interval
// scan; generation is inside the
// timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "300 cases: checksum N".
//

fn min_operations(
        nums1: &[i64], nums2: &[i64])
        -> i64 {
    let n = nums1.len();
    let target = nums2[n];
    let mut total: i64 = 1;
    let mut covered = false;
    let mut extra: i64 = 1000000000;
    for i in 0..n {
        let lo = nums1[i].min(nums2[i]);
        let hi = nums1[i].max(nums2[i]);
        total += hi - lo;
        if lo <= target && target <= hi {
            covered = true;
        }
        extra = extra.min(
            (nums1[i] - target).abs());
        extra = extra.min(
            (nums2[i] - target).abs());
    }
    if !covered {
        total += extra;
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3724;
    let mut check: i64 = 0;
    for _case in 0..300 {
        let mut nums1: Vec<i64> = Vec::new();
        for _t in 0..1000 {
            nums1.push(1
                + next_random(&mut seed)
                % 100000);
        }
        let mut nums2: Vec<i64> = Vec::new();
        for _t in 0..1001 {
            nums2.push(1
                + next_random(&mut seed)
                % 100000);
        }
        check = ((check * 131
            + min_operations(
                &nums1, &nums2))
            % 1000000007 + 1000000007)
            % 1000000007;
    }
    println!("300 cases: checksum {}", check);
}
