// Bench for LeetCode #3660: the star
// arm on 120 cases generated in the
// loop. Each case has n = 25000 values
// drawn from the LCG seeded 3660 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across cases. The first
// draw of a case picks the shape by
// its parity, 60 cases each: even,
// values uniform in 1..1000, where a
// deep dip bridges nearly everything
// to near the maximum; odd, values
// 1 + i + draw % 7, ascending with
// local dips, where most indices
// answer near their own value and the
// prefix maximum rarely exceeds the
// suffix minimum by much. Either way
// the whole array is scanned twice --
// prefix maxima left to right, then
// the answer right to left against the
// suffix minimum -- and every answer
// element is folded into the sink, so
// no case exits early. Generation is
// inside the timed region for every
// implementation. The sink folds each
// answer element in order as check =
// (check * 131 + ans[i]) % 1000000007
// and prints "120 cases: checksum N".

fn jump_game_ix(nums: &[i64]) -> Vec<i64> {
    let n = nums.len();
    if n == 0 {
        return Vec::new();
    }
    let mut pre: Vec<i64> = Vec::new();
    let mut best = nums[0];
    for &x in nums {
        if x > best {
            best = x;
        }
        pre.push(best);
    }
    let mut ans: Vec<i64> = vec![0; n];
    ans[n - 1] = pre[n - 1];
    let mut suf = nums[n - 1];
    for i in (0..n - 1).rev() {
        ans[i] = if pre[i] > suf {
            ans[i + 1]
        } else {
            pre[i]
        };
        if nums[i] < suf {
            suf = nums[i];
        }
    }
    ans
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3660;
    let mut check: i64 = 0;
    for _case in 0..120 {
        let ascending =
            next_random(&mut state) % 2 == 1;
        let mut nums: Vec<i64> = Vec::new();
        for i in 0..25000 {
            let draw = next_random(&mut state);
            if ascending {
                nums.push(1 + i + draw % 7);
            } else {
                nums.push(1 + draw % 1000);
            }
        }
        let ans = jump_game_ix(&nums);
        for v in ans {
            check = (check * 131 + v)
                % 1000000007;
        }
    }
    println!("120 cases: checksum {}", check);
}
