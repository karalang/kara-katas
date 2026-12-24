// LeetCode #2361 bench -- Rust: the star arm (two-state DP) on
// 20000 random cases from the LCG: length 1..100, segment costs
// and boarding fee 1..100. Every answer is folded into the
// checksum, so the whole output vector is forced.

fn minimum_costs(regular: &[i64], express: &[i64], express_cost: i64) -> Vec<i64> {
    let inf = 1i64 << 60;
    let mut reg = 0i64;
    let mut exp = inf;
    let mut costs = Vec::new();
    for i in 0..regular.len() {
        let next_reg = reg.min(exp) + regular[i];
        let next_exp = (reg + express_cost).min(exp) + express[i];
        reg = next_reg;
        exp = next_exp;
        costs.push(reg.min(exp));
    }
    costs
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 2361;
    let mut check: i64 = 0;
    for _ in 0..20000 {
        let n = 1 + next_random(&mut seed) % 100;
        let fee = 1 + next_random(&mut seed) % 100;
        let mut regular: Vec<i64> = Vec::new();
        let mut express: Vec<i64> = Vec::new();
        for _ in 0..n {
            regular.push(1 + next_random(&mut seed) % 100);
            express.push(1 + next_random(&mut seed) % 100);
        }
        for got in minimum_costs(&regular, &express, fee) {
            check = (check * 131 + got) % 1000000007;
        }
    }
    println!("20000 random cases: checksum {}", check);
}
