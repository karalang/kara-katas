// Bench for LeetCode #3583: the star arm on 20
// cases of n = 100000 (the constraint ceiling),
// generated in the loop from the LCG (seed
// 3583, continuing across cases): each value is
// draw % 16, so values lie in 0..15 and doubled
// outer values occur constantly -- a small
// value range is what makes the count large and
// exercises the product-and-modulo step at
// nearly every middle. Generation is inside the
// timed region for every implementation. The
// sink folds every answer as check = (check *
// 131 + got % 1000000007) % 1000000007 and
// prints "20 cases: checksum N".

fn special_triplets(nums: &[i64]) -> i64 {
    let mut mx: i64 = 0;
    for &x in nums {
        if x > mx {
            mx = x;
        }
    }
    let mut left = vec![0i64; (mx + 1) as usize];
    let mut right = vec![0i64; (mx + 1) as usize];
    for &x in nums {
        right[x as usize] += 1;
    }
    let mut ans: i64 = 0;
    for &x in nums {
        right[x as usize] -= 1;
        if 2 * x <= mx {
            ans = (ans
                + left[(2 * x) as usize]
                    * right[(2 * x) as usize])
                % 1000000007;
        }
        left[x as usize] += 1;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3583;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            nums.push(next_random(&mut seed) % 16);
        }
        let got = special_triplets(&nums);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
