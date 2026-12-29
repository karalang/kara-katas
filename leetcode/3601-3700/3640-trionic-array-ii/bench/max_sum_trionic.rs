// Bench for LeetCode #3640: the star
// arm on 20 queries, each at the
// constraint ceiling of n = 100000,
// generated in the loop from the LCG
// seeded 3640 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws a
// kind, then the first and middle
// segment lengths a and b, each uniform
// in 20000..39999 steps (the last
// segment takes the remaining 99999 - a
// - b steps), then one step size
// uniform in 1..3 per step, walking up
// from -30000, then down, then up. Kind
// 0 is trionic as built; kind 1 flips
// the very last step down, trimming the
// best final segment by one step while
// the scan still walks the whole array
// either way. Values stay within about
// -90000..90000, inside the constraint
// range, and every query has a trionic
// subarray. Generation is inside the
// timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 +
// answer + 400000000000000) %
// 1000000007 and prints "20 cases:
// checksum N".

const NEG: i64 = -400000000000000;

fn max_sum_trionic(nums: &[i64]) -> i64 {
    if nums.len() < 4 {
        return NEG;
    }
    let mut ans = NEG;
    let mut up1: i64 = 0;
    let mut down: i64 = 0;
    let mut up2: i64 = 0;
    let mut has_up1 = false;
    let mut has_down = false;
    let mut has_up2 = false;
    for i in 1..nums.len() {
        if nums[i] > nums[i - 1] {
            let mut new_up2 = NEG;
            let mut new_has_up2 = false;
            if has_down {
                new_up2 = new_up2.max(down + nums[i]);
                new_has_up2 = true;
            }
            if has_up2 {
                new_up2 = new_up2.max(up2 + nums[i]);
                new_has_up2 = true;
            }
            let mut cand = nums[i - 1] + nums[i];
            if has_up1 {
                cand = cand.max(up1 + nums[i]);
            }
            up1 = cand;
            has_up1 = true;
            has_down = false;
            up2 = new_up2;
            has_up2 = new_has_up2;
            if has_up2 {
                ans = ans.max(up2);
            }
        } else if nums[i] < nums[i - 1] {
            let mut new_down = NEG;
            let mut new_has_down = false;
            if has_up1 {
                new_down =
                    new_down.max(up1 + nums[i]);
                new_has_down = true;
            }
            if has_down {
                new_down =
                    new_down.max(down + nums[i]);
                new_has_down = true;
            }
            down = new_down;
            has_down = new_has_down;
            has_up1 = false;
            has_up2 = false;
        } else {
            has_up1 = false;
            has_down = false;
            has_up2 = false;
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
    let mut state: i64 = 3640;
    let mut check: i64 = 0;
    for _q in 0..20 {
        let kind = next_random(&mut state) % 2;
        let a = 20000
            + next_random(&mut state) % 20000;
        let b = 20000
            + next_random(&mut state) % 20000;
        let c = 99999 - a - b;
        let mut cur: i64 = -30000;
        let mut nums: Vec<i64> = vec![cur];
        for _i in 0..a {
            cur += 1 + next_random(&mut state) % 3;
            nums.push(cur);
        }
        for _i in 0..b {
            cur -= 1 + next_random(&mut state) % 3;
            nums.push(cur);
        }
        for i in 0..c {
            let step =
                1 + next_random(&mut state) % 3;
            if kind == 1 && i == c - 1 {
                cur -= step;
            } else {
                cur += step;
            }
            nums.push(cur);
        }
        check = (check * 131
            + max_sum_trionic(&nums)
            + 400000000000000) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
