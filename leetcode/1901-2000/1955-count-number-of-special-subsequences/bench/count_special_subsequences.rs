// LeetCode #1955 bench: ten lists of 10^5 values built once, five of
// random 0s, 1s and 2s and five of runs of 1 to 20 of each in turn, then 500
// calls of the ★ arm, each on the list the checksum so far picks.

const MOD: i64 = 1000000007;

fn count_special_subsequences(nums: &[i64]) -> i64 {
    // `zeros` counts the subsequences of zeros alone, `ones` those of zeros
    // then ones, `twos` the special ones
    let mut zeros = 0;
    let mut ones = 0;
    let mut twos = 0;
    for &x in nums {
        if x == 0 {
            zeros = (2 * zeros + 1) % MOD;
        } else if x == 1 {
            ones = (2 * ones + zeros) % MOD;
        } else {
            twos = (2 * twos + ones) % MOD;
        }
    }
    twos
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1955;
    let mut lists: Vec<Vec<i64>> = Vec::new();
    for k in 0..10 {
        let mut nums: Vec<i64> = Vec::new();
        let mut stage = 0;
        while nums.len() < 100000 {
            if k % 2 == 0 {
                nums.push(next_random(&mut seed) % 3);
            } else {
                let run = 1 + next_random(&mut seed) % 20;
                for _ in 0..run {
                    if nums.len() < 100000 {
                        nums.push(stage);
                    }
                }
                stage = (stage + 1) % 3;
            }
        }
        lists.push(nums);
    }
    let mut check: i64 = 0;
    for _ in 0..500 {
        check = (check * 31 + count_special_subsequences(&lists[(check % 10) as usize])) % 1000000007;
    }
    println!("500 calls: checksum {}", check);
}
