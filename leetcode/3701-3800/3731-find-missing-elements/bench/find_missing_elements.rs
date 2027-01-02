// Bench for LeetCode #3731: the star
// arm on 5000 cases generated in the
// loop, each 128 unique values (first
// value 1..5, each later value up by
// 1..3, so 0..2 integers are missing
// between neighbours) shuffled by
// Fisher-Yates, from the LCG seeded
// 3731 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Each case sorts a copy and
// enumerates the gaps between
// adjacent values; generation is
// inside the timed region for every
// implementation. The sink folds each
// answer's length and then its values
// with fold(check, v) = ((check * 131
// + v) % 1000000007 + 1000000007) %
// 1000000007 and prints "5000 cases:
// checksum N".

fn find_missing_elements(nums: &[i64])
        -> Vec<i64> {
    let mut a = nums.to_vec();
    a.sort();
    let mut ans: Vec<i64> = Vec::new();
    if a.len() < 2 {
        return ans;
    }
    for i in 0..a.len() - 1 {
        for x in a[i] + 1..a[i + 1] {
            ans.push(x);
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3731;
    let mut check: i64 = 0;
    for _case in 0..5000 {
        let mut nums: Vec<i64> = Vec::new();
        let mut v = 1
            + next_random(&mut seed) % 5;
        for i in 0..128 {
            if i > 0 {
                v += 1
                    + next_random(&mut seed) % 3;
            }
            nums.push(v);
        }
        let mut i: i64 = 127;
        while i > 0 {
            let j = next_random(&mut seed)
                % (i + 1);
            nums.swap(i as usize, j as usize);
            i -= 1;
        }
        let ans = find_missing_elements(&nums);
        check = ((check * 131 + ans.len() as i64)
            % 1000000007 + 1000000007)
            % 1000000007;
        for x in ans.iter() {
            check = ((check * 131 + x)
                % 1000000007 + 1000000007)
                % 1000000007;
        }
    }
    println!("5000 cases: checksum {}",
        check);
}
