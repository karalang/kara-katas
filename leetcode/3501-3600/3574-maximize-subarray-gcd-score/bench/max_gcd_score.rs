// Bench for LeetCode #3574: the star arm
// on 20 cases of n = 1500 with k = 750,
// generated in the loop from the LCG (seed
// 3574, continuing across cases): each
// value combines two draws as
// 1 + (hi * 32768 + lo) % 1000000000.
// Generation is inside the timed region
// for every implementation. The sink folds
// every answer as check = (check * 131 +
// got % 1000000007) % 1000000007 and prints
// "20 cases: checksum N".

fn gcd2(a0: i64, b0: i64) -> i64 {
    let mut a = a0;
    let mut b = b0;
    while b != 0 {
        let t = a % b;
        a = b;
        b = t;
    }
    a
}

fn valuation(x0: i64) -> i64 {
    let mut x = x0;
    let mut v: i64 = 0;
    while x % 2 == 0 {
        x /= 2;
        v += 1;
    }
    v
}

fn max_gcd_score(nums: &[i64], k: i64) -> i64 {
    let n = nums.len();
    let vals: Vec<i64> =
        nums.iter().map(|&x| valuation(x)).collect();
    let mut best: i64 = 0;
    for i in 0..n {
        let mut g: i64 = 0;
        let mut minv: i64 = 64;
        let mut cnt: i64 = 0;
        for j in i..n {
            g = gcd2(g, nums[j]);
            if vals[j] < minv {
                minv = vals[j];
                cnt = 1;
            } else if vals[j] == minv {
                cnt += 1;
            }
            let gg = if cnt <= k { g * 2 } else { g };
            let score = (j - i + 1) as i64 * gg;
            if score > best {
                best = score;
            }
        }
    }
    best
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3574;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut nums: Vec<i64> = Vec::new();
        for _i in 0..1500 {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            nums.push(1 + (hi * 32768 + lo) % 1000000000);
        }
        let got = max_gcd_score(&nums, 750);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("20 cases: checksum {}", check);
}
