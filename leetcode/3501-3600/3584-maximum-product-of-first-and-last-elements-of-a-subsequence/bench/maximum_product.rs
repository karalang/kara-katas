// Bench for LeetCode #3584: the star arm on 20
// cases of n = 100000 (the constraint ceiling),
// generated in the loop from the LCG (seed
// 3584, continuing across cases): each value is
// draw % 2001 - 1000, so values lie in
// -1000..1000 with both signs dense, and m
// spreads deterministically over the cases as
// 2 + (case * 4999) % 99999, so the eligible-
// prefix boundary lands at a different depth
// each case. Generation is inside the timed
// region for every implementation. Answers can
// be negative, so the sink folds every answer
// as check = (check * 131 + ((got % 1000000007)
// + 1000000007) % 1000000007) % 1000000007 and
// prints "20 cases: checksum N".

fn maximum_product(nums: &[i64], m: i64) -> i64 {
    if m == 1 {
        let mut ans: i64 = 0;
        for &x in nums {
            ans = ans.max(x * x);
        }
        return ans;
    }
    let n = nums.len() as i64;
    let mut pre_min = nums[0];
    let mut pre_max = nums[0];
    let mut ans = i64::MIN;
    for j in m - 1..n {
        if j > m - 1 {
            let x = nums[(j - m + 1) as usize];
            pre_min = pre_min.min(x);
            pre_max = pre_max.max(x);
        }
        let y = nums[j as usize];
        let cand = if y >= 0 {
            pre_max * y
        } else {
            pre_min * y
        };
        ans = ans.max(cand);
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3584;
    let mut check: i64 = 0;
    for c in 0..20i64 {
        let m = 2 + (c * 4999) % 99999;
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            nums.push(next_random(&mut seed) % 2001 - 1000);
        }
        let got = maximum_product(&nums, m);
        check = (check * 131
            + ((got % 1000000007) + 1000000007) % 1000000007)
            % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
