// LeetCode #2505 bench -- Rust: the star arm (set-bit counts
// with pair carries) on 100 random cases from the LCG:
// 1..32768 elements each, values 0..1000000000 built from two
// LCG draws (the high draw shifted up 15 bits, OR the low
// draw, modulo 1000000001).

fn subsequence_sum_or(nums: &[i64]) -> i64 {
    let mut counts = [0i64; 64];
    for &x in nums {
        let mut v = x;
        while v != 0 {
            counts[v.trailing_zeros() as usize] += 1;
            v &= v - 1;
        }
    }
    let mut ans: i64 = 0;
    for bit in 0..63 {
        if counts[bit] > 0 {
            ans |= 1 << bit;
        }
        counts[bit + 1] += counts[bit] / 2;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2505;
    let mut check: i64 = 0;
    for _ in 0..100 {
        let n = 1 + next_random(&mut seed) % 32768;
        let mut nums: Vec<i64> = Vec::new();
        for _ in 0..n {
            let hi = next_random(&mut seed);
            let lo = next_random(&mut seed);
            nums.push(((hi << 15) | lo) % 1000000001);
        }
        let got = subsequence_sum_or(&nums);
        check = (check * 131 + got) % 1000000007;
    }
    println!("100 random cases: checksum {}", check);
}
