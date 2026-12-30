// Bench for LeetCode #3672: the star arm on
// 3 cases generated in the loop. Each case is
// 100000 elements -- the length ceiling -- drawn
// from the LCG seeded 3672, state = (state *
// 1103515245 + 12345) % 2147483648, each element
// state % 100000 + 1 after one LCG step, so
// values span the whole 1..100000 range,
// continuing across cases, with k = 5000. Each
// case runs the full star arm: a count array
// indexed by value and a lazy-deletion heap of
// (-frequency, value) pairs. Generation is
// inside the timed region for every
// implementation. The sink folds every answer as
// check = (check * 131 + ans) % 1000000007 and
// prints "3 cases: checksum N".
//

use std::cmp::Reverse;
use std::collections::BinaryHeap;

fn mode_weight(nums: &[i64], k: i64) -> i64 {
    if k <= 0 || k > nums.len() as i64 {
        return 0;
    }
    let m = *nums.iter().max().unwrap();
    let mut cnt: Vec<i64> =
        vec![0; (m + 1) as usize];
    let mut heap: BinaryHeap<Reverse<(i64, i64)>> =
        BinaryHeap::new();
    let mut ans: i64 = 0;
    for i in 0..nums.len() {
        let x = nums[i];
        cnt[x as usize] += 1;
        heap.push(Reverse((-cnt[x as usize], x)));
        if i as i64 >= k {
            let y = nums[i - k as usize];
            cnt[y as usize] -= 1;
            heap.push(
                Reverse((-cnt[y as usize], y)));
        }
        if i as i64 >= k - 1 {
            loop {
                let top = heap.peek().unwrap().0;
                if -top.0 == cnt[top.1 as usize] {
                    ans += -top.0 * top.1;
                    break;
                }
                heap.pop();
            }
        }
    }
    ans
}

fn main() {
    let mut state: i64 = 3672;
    let mut check: i64 = 0;
    for _case in 0..3 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            state = (state * 1103515245
                + 12345) % 2147483648;
            nums.push(state % 100000 + 1);
        }
        let ans = mode_weight(&nums, 5000);
        check = (check * 131 + ans)
            % 1000000007;
    }
    println!("3 cases: checksum {}", check);
}
