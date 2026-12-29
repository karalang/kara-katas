// Bench for LeetCode #3637: the star
// arm on 20000 queries, each at the
// constraint ceiling of n = 100,
// generated in the loop from the LCG
// seeded 3637 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws a
// kind, then the first and middle
// segment lengths a and b, each
// uniform in 20..39 steps (the last
// segment takes the remaining
// 99 - a - b steps), then one step
// size uniform in 1..3 per step,
// walking up from -300, then down,
// then up. Kind 0 is trionic as
// built; kind 1 flips the very last
// step down, so the array rises,
// falls, rises and falls once at the
// end and is not trionic, while the
// scan still walks the whole array
// either way. Values stay within
// -400..0, inside the -1000..1000
// constraint range. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer bit as check =
// (check * 131 + bit) % 1000000007
// and prints "20000 cases: checksum
// N".
//

fn is_trionic(nums: &[i64]) -> bool {
    let n = nums.len() as i64;
    if n < 4 {
        return false;
    }
    let mut i: i64 = 0;
    while i + 1 < n
        && nums[i as usize]
            < nums[(i + 1) as usize]
    {
        i += 1;
    }
    if i == 0 {
        return false;
    }
    let p = i;
    while i + 1 < n
        && nums[i as usize]
            > nums[(i + 1) as usize]
    {
        i += 1;
    }
    if i == p || i == n - 1 {
        return false;
    }
    while i + 1 < n
        && nums[i as usize]
            < nums[(i + 1) as usize]
    {
        i += 1;
    }
    i == n - 1
}

fn next_random(state: &mut i64) -> i64 {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    *state / 65536
}

fn main() {
    let mut state: i64 = 3637;
    let mut check: i64 = 0;
    for _q in 0..20000 {
        let kind = next_random(&mut state) % 2;
        let a = 20 + next_random(&mut state) % 20;
        let b = 20 + next_random(&mut state) % 20;
        let c = 99 - a - b;
        let mut cur: i64 = -300;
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
        let mut got: i64 = 0;
        if is_trionic(&nums) {
            got = 1;
        }
        check = (check * 131 + got)
            % 1000000007;
    }
    println!("20000 cases: checksum {}", check);
}
