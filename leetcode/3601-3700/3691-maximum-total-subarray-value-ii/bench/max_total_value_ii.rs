// Bench for LeetCode #3691: the star arm on
// 20 cases generated in the loop. The LCG
// seeded 3691 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 2500 elements, each
// element state % 1000000000 after one LCG
// step, so values span 0..999999999, with
// k = 8000 subarrays asked for. Each case
// builds the sparse tables and merges the
// per-left-end value lists through a binary
// heap; the answer x folds into the sink as
// check = (check * 131 + x) % 1000000007.
// Generation is inside the timed region for
// every implementation. Prints "20 cases:
// checksum N".
//

use std::collections::BinaryHeap;

fn range_value(
    st_max: &Vec<Vec<i64>>,
    st_min: &Vec<Vec<i64>>,
    logs: &Vec<i64>,
    l: i64,
    r: i64,
) -> i64 {
    let j = logs[(r - l + 1) as usize] as usize;
    let span = 1i64 << j;
    let hi = st_max[j][l as usize]
        .max(st_max[j][(r - span + 1) as usize]);
    let lo = st_min[j][l as usize]
        .min(st_min[j][(r - span + 1) as usize]);
    hi - lo
}

fn max_total_value_ii(nums: &Vec<i64>, k: i64) -> i64 {
    let n = nums.len() as i64;
    if n == 0 || k <= 0 {
        return 0;
    }
    let total = n * (n + 1) / 2;
    let take = k.min(total);
    let mut logs: Vec<i64> = vec![0, 0];
    for i in 2..n + 1 {
        logs.push(logs[(i / 2) as usize] + 1);
    }
    let mut st_max: Vec<Vec<i64>> = vec![nums.clone()];
    let mut st_min: Vec<Vec<i64>> = vec![nums.clone()];
    let mut level = 1i64;
    while (1i64 << level) <= n {
        let step = 1i64 << (level - 1);
        let count = n - (1i64 << level) + 1;
        let mut row_max: Vec<i64> = Vec::new();
        let mut row_min: Vec<i64> = Vec::new();
        for i in 0..count {
            row_max.push(
                st_max[(level - 1) as usize][i as usize].max(
                    st_max[(level - 1) as usize]
                        [(i + step) as usize],
                ),
            );
            row_min.push(
                st_min[(level - 1) as usize][i as usize].min(
                    st_min[(level - 1) as usize]
                        [(i + step) as usize],
                ),
            );
        }
        st_max.push(row_max);
        st_min.push(row_min);
        level += 1;
    }
    let mut heap: BinaryHeap<(i64, i64, i64)> =
        BinaryHeap::new();
    for l in 0..n {
        heap.push((
            range_value(&st_max, &st_min, &logs, l, n - 1),
            l,
            n - 1,
        ));
    }
    let mut ans: i64 = 0;
    for _ in 0..take {
        let top = heap.pop().unwrap();
        ans += top.0;
        if top.2 > top.1 {
            heap.push((
                range_value(
                    &st_max, &st_min, &logs, top.1,
                    top.2 - 1,
                ),
                top.1,
                top.2 - 1,
            ));
        }
    }
    ans
}

fn main() {
    let mut state: i64 = 3691;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..2500 {
            state = (state * 1103515245 + 12345)
                % 2147483648;
            nums.push(state % 1000000000);
        }
        let ans = max_total_value_ii(&nums, 8000);
        check = (check * 131 + ans) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
