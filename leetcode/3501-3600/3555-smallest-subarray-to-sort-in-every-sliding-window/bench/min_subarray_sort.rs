// LeetCode #3555 bench -- Rust: the
// star arm (prefix-max and
// suffix-min boundary scans per
// window, answer the first-to-last
// unsettled span or 0) on 30 arrays
// of n = 1000 with k = 500, generated
// in the loop from the LCG (seed
// 3555), values in 1..1000000.
// Generation is inside the timed
// region. The checksum folds in
// every window answer as check =
// (check * 131 + got + 1) %
// 1000000007.

fn min_subarray_sort(nums: &Vec<i64>,
        k: i64) -> Vec<i64> {
    let mut answer: Vec<i64> = Vec::new();
    if k < 1 || k > nums.len() as i64 {
        return answer;
    }
    let k = k as usize;
    for s in 0..nums.len() - k + 1 {
        let window = &nums[s..s + k];
        let mut prefix_max: Vec<i64> =
            vec![0; k];
        let mut suffix_min: Vec<i64> =
            vec![0; k];
        for i in 0..k {
            if i == 0 {
                prefix_max[i] = window[i];
            } else {
                prefix_max[i] =
                    prefix_max[i - 1]
                        .max(window[i]);
            }
        }
        for i in (0..k).rev() {
            if i == k - 1 {
                suffix_min[i] = window[i];
            } else {
                suffix_min[i] =
                    suffix_min[i + 1]
                        .min(window[i]);
            }
        }
        let mut first: i64 = -1;
        let mut last: i64 = -1;
        for i in 0..k {
            let unsettled =
                (i > 0
                    && prefix_max[i - 1]
                        > window[i])
                || (i + 1 < k
                    && suffix_min[i + 1]
                        < window[i]);
            if unsettled {
                if first < 0 {
                    first = i as i64;
                }
                last = i as i64;
            }
        }
        if first < 0 {
            answer.push(0);
        } else {
            answer.push(last - first + 1);
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let n: i64 = 1000;
    let k: i64 = 500;
    let mut seed: i64 = 3555;
    let mut check: i64 = 0;
    for _case in 0..30 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..n {
            nums.push(1
                + next_random(&mut seed)
                    % 1000000);
        }
        let answer =
            min_subarray_sort(&nums, k);
        for got in answer.iter() {
            check = (check * 131 + *got + 1)
                % 1000000007;
        }
    }
    println!("30 cases: checksum {}", check);
}
