// Bench for LeetCode #3577: the star arm
// on 50 cases of n = 100000, generated in
// the loop from the LCG (seed 3577,
// continuing across cases):
// complexity[0] = 1 and each tail value
// is 2 + draw % 1000000, so every case is
// unblocked and the scan plus the
// (n - 1)! factorial loop both run in
// full. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + got % 1000000007) %
// 1000000007 and prints "50 cases:
// checksum N".

fn count_permutations(complexity: &[i64]) -> i64 {
    let n = complexity.len();
    for i in 1..n {
        if complexity[i] <= complexity[0] {
            return 0;
        }
    }
    let mut ans: i64 = 1;
    for i in 2..n {
        ans = ans * i as i64 % 1000000007;
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3577;
    let mut check: i64 = 0;
    for _case in 0..50 {
        let mut complexity: Vec<i64> = Vec::new();
        complexity.push(1);
        for _i in 1..100000 {
            complexity.push(2 + next_random(&mut seed) % 1000000);
        }
        let got = count_permutations(&complexity);
        check = (check * 131 + got % 1000000007) % 1000000007;
    }
    println!("50 cases: checksum {}", check);
}
