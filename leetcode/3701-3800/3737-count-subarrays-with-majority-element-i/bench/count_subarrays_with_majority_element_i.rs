// Bench for LeetCode #3737: the star
// arm on 1000 cases generated in the
// loop, each nums of length 1000 (the
// constraint cap) with values drawn as
// 2, 2, 1, 3 uniformly, so target 2 is
// half the draws and the prefix sums
// wander around 0, from the LCG seeded
// 3737 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Generation is inside the timed region
// for every implementation. The sink
// folds each answer with fold(check,
// ans), fold(c, v) = (c * 131 + v) %
// 1000000007, and prints "1000 cases:
// checksum N".

fn bit_add(bit: &mut [i64], idx: i64) {
    let mut i = idx;
    while (i as usize) < bit.len() {
        bit[i as usize] += 1;
        i += i & -i;
    }
}

fn bit_sum(bit: &[i64], idx: i64) -> i64 {
    let mut i = idx;
    let mut total: i64 = 0;
    while i > 0 {
        total += bit[i as usize];
        i -= i & -i;
    }
    total
}

fn count_subarrays_with_majority_element_i(
        nums: &[i64], target: i64) -> i64 {
    let n = nums.len() as i64;
    let mut bit: Vec<i64> =
        vec![0; (2 * n + 4) as usize];
    let offset = n + 1;
    let mut pref: i64 = 0;
    let mut ans: i64 = 0;
    bit_add(&mut bit, pref + offset);
    for x in nums.iter() {
        if *x == target {
            pref += 1;
        } else {
            pref -= 1;
        }
        ans += bit_sum(&bit,
            pref + offset - 1);
        bit_add(&mut bit, pref + offset);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn gen_biased(n: usize, seed: &mut i64)
        -> Vec<i64> {
    let mut nums: Vec<i64> = Vec::new();
    for _t in 0..n {
        let k = next_random(seed) % 4;
        if k < 2 {
            nums.push(2);
        } else if k == 2 {
            nums.push(1);
        } else {
            nums.push(3);
        }
    }
    nums
}

fn main() {
    let mut seed: i64 = 3737;
    let mut check: i64 = 0;
    for _case in 0..1000 {
        let nums = gen_biased(1000,
            &mut seed);
        let ans =
            count_subarrays_with_majority_element_i(&nums, 2);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("1000 cases: checksum {}",
        check);
}
