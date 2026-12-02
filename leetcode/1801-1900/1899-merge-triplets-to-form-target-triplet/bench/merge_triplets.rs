// LeetCode #1899: Merge Triplets to Form Target Triplet --
// the bench in Rust: the ★ arm over 500 calls on 20 lists of 10^5 random
// triplets, built once, each call's list drawn from the checksum so far.
// Each call is handed the list itself, not a copy.

fn merge_triplets(triplets: &[Vec<i64>], target: &[i64]) -> bool {
    let mut met = [false; 3];
    for t in triplets {
        if t[0] <= target[0] && t[1] <= target[1] && t[2] <= target[2] {
            for i in 0..3 {
                if t[i] == target[i] {
                    met[i] = true;
                }
            }
        }
    }
    met[0] && met[1] && met[2]
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1899i64;
    let mut cases: Vec<Vec<Vec<i64>>> = Vec::new();
    let mut targets: Vec<Vec<i64>> = Vec::new();
    for c in 0..20usize {
        let mut ts: Vec<Vec<i64>> = Vec::new();
        for _ in 0..100000 {
            let mut t: Vec<i64> = Vec::new();
            for _ in 0..3 {
                t.push(1 + next_random(&mut seed) % 1000);
            }
            ts.push(t);
        }
        let mut target = vec![0i64, 0, 0];
        for k in 0..100 {
            for i in 0..3 {
                target[i] = target[i].max(ts[k * 1000][i]);
            }
        }
        if c % 2 == 1 {
            target[c % 3] += 1;
        }
        cases.push(ts);
        targets.push(target);
    }
    let mut check: i64 = 0;
    for call in 0..500i64 {
        let c = ((check * 7 + call) % 20) as usize;
        check = (check * 31 + if merge_triplets(&cases[c], &targets[c]) { 2 } else { 1 }) % 1000000007;
    }
    println!("500 calls: checksum {}", check);
}
