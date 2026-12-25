// Bench for LeetCode #3618: the star
// arm on 50 queries, each an array of
// 100000 elements generated in the
// loop from the LCG seeded 3618 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536
// -- continuing across queries. Each
// element is two draws folded as ((r1
// * 32768 + r2) % 2000000001) -
// 1000000000, uniform over [-10^9,
// 10^9]. Generation is inside the
// timed region for every
// implementation. The star arm sieves
// the index range 0..n-1 and folds a
// signed accumulator (+nums[i] at
// prime indices, -nums[i] elsewhere),
// answering its absolute value. The
// sink folds every answer as check =
// (check * 131 + ans % 1000000007) %
// 1000000007 and prints "50 cases:
// checksum N".

fn split_array(nums: &[i64]) -> i64 {
    let n = nums.len();
    let mut is_prime = vec![true; n];
    if n > 0 {
        is_prime[0] = false;
    }
    if n > 1 {
        is_prime[1] = false;
    }
    let mut p = 2usize;
    while p * p < n {
        if is_prime[p] {
            let mut j = p * p;
            while j < n {
                is_prime[j] = false;
                j += p;
            }
        }
        p += 1;
    }
    let mut diff: i64 = 0;
    for i in 0..n {
        if is_prime[i] {
            diff += nums[i];
        } else {
            diff -= nums[i];
        }
    }
    diff.abs()
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3618;
    let mut check: i64 = 0;
    for _q in 0..50 {
        let mut nums: Vec<i64> =
            Vec::with_capacity(100000);
        for _i in 0..100000 {
            let v = (next_random(&mut state)
                * 32768
                + next_random(&mut state))
                % 2000000001 - 1000000000;
            nums.push(v);
        }
        let ans = split_array(&nums);
        check = (check * 131
            + ans % 1000000007)
            % 1000000007;
    }
    println!("50 cases: checksum {}", check);
}
