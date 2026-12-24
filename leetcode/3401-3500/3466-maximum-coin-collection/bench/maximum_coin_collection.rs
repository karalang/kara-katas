// LeetCode #3466 bench -- Rust: the star arm (the
// three-state Kadane DP) on 200 random cases of
// n = 100000 from the LCG, values in -1000..1000,
// lane1 drawn before lane2 in each case. The checksum
// folds in each answer, negative-safe.

fn max_coins(lane1: &[i64], lane2: &[i64]) -> i64 {
    let mut s0: i64 = -4000000000000000000;
    let mut s1: i64 = -4000000000000000000;
    let mut s2: i64 = -4000000000000000000;
    let mut answer: i64 = -4000000000000000000;
    for i in 0..lane1.len() {
        let next0 = lane1[i] + s0.max(0);
        let next1 = lane2[i] + s0.max(s1).max(0);
        let next2 = lane1[i] + s1.max(s2);
        s0 = next0;
        s1 = next1;
        s2 = next2;
        answer = answer.max(s0).max(s1).max(s2);
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3466;
    let mut check: i64 = 0;
    for _case in 0..200 {
        let mut lane1: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            lane1.push(next_random(&mut seed) % 2001 - 1000);
        }
        let mut lane2: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            lane2.push(next_random(&mut seed) % 2001 - 1000);
        }
        check = ((check * 131 + max_coins(&lane1, &lane2))
            % 1000000007 + 1000000007) % 1000000007;
    }
    println!("200 random cases: checksum {}", check);
}
