// Bench for LeetCode #3732: the star arm on
// 5000 cases generated in the loop, each 512
// values in -100000..100000 from the LCG seeded
// 3732 (state = (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536; two draws
// a, b per value, value = (a * 32768 + b) %
// 200001 - 100000), continuing across cases.
// Each case keeps the two largest absolute
// values in one pass and multiplies them by
// 100000; generation is inside the timed region
// for every implementation. The sink folds each
// answer with fold(check, ans) = ((check * 131
// + ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "5000 cases: checksum
// N".

fn max_product(nums: &[i64]) -> i64 {
    if nums.len() < 3 {
        return 0;
    }
    let mut top: i64 = 0;
    let mut second: i64 = 0;
    for &v in nums {
        let x = v.abs();
        if x > top {
            second = top;
            top = x;
        } else if x > second {
            second = x;
        }
    }
    top * second * 100000
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3732;
    let mut check: i64 = 0;
    for _case in 0..5000 {
        let mut nums: Vec<i64> = Vec::new();
        for _t in 0..512 {
            let a = next_random(&mut seed);
            let b = next_random(&mut seed);
            nums.push((a * 32768 + b) % 200001
                - 100000);
        }
        check = ((check * 131
            + max_product(&nums))
            % 1000000007 + 1000000007)
            % 1000000007;
    }
    println!("5000 cases: checksum {}",
        check);
}
