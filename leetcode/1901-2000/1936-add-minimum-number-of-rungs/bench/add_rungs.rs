// bench: LeetCode #1936 Add Minimum Number of Rungs, the ★ arm in Rust. The
// same workload as add_rungs.kara.
fn add_rungs(rungs: &[i64], dist: i64) -> i64 {
    let mut below = 0;
    let mut added = 0;
    for &r in rungs {
        added += (r - below - 1) / dist;
        below = r;
    }
    added
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 1936i64;
    let mut ladders: Vec<Vec<i64>> = Vec::new();
    for _ in 0..10 {
        let mut rungs = Vec::new();
        let mut top = 0i64;
        for _ in 0..100000 {
            top += 1 + next_random(&mut seed) % 19999;
            rungs.push(top);
        }
        ladders.push(rungs);
    }
    let mut check = 0i64;
    for _ in 0..1000 {
        let dist = 1 + check % 10000;
        check = (check * 31 + add_rungs(&ladders[(check % 10) as usize], dist) + 1) % 1000000007;
    }
    println!("1000 calls: checksum {check}");
}
