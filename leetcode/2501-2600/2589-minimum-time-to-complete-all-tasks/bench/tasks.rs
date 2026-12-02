// LeetCode #2589: Minimum Time to Complete All Tasks -- the ★ arm in
// Rust, benched: the same greedy over a Vec<bool> of on seconds and the
// same workload as tasks.kara.

fn find_minimum_time(tasks: &[Vec<i64>]) -> i64 {
    let mut order = tasks.to_vec();
    order.sort_by_key(|t| t[1]);
    let last = order[order.len() - 1][1];
    let mut on = vec![false; (last + 1) as usize];
    let mut total = 0;
    for task in order.iter() {
        let (start, end, duration) = (task[0] as usize, task[1] as usize, task[2]);
        let mut need = duration;
        for t in start..end + 1 {
            if on[t] {
                need -= 1;
            }
        }
        let mut t = end;
        while need > 0 {
            if !on[t] {
                on[t] = true;
                need -= 1;
                total += 1;
            }
            t -= 1;
        }
    }
    total
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_task(seed: &mut i64) -> Vec<i64> {
    let end = next_random(seed) % 2000 + 1;
    let start = next_random(seed) % end + 1;
    let duration = next_random(seed) % (end - start + 1) + 1;
    vec![start, end, duration]
}

fn main() {
    let mut seed = 2589;
    let mut lists: Vec<Vec<Vec<i64>>> = Vec::new();
    for _ in 0..4 {
        lists.push((0..2000).map(|_| random_task(&mut seed)).collect());
    }
    let count = lists.len();
    let mut check: i64 = 0;
    for pass in 0..60i64 {
        for l in 0..count {
            let at = (next_random(&mut seed) % 2000) as usize;
            lists[l][at] = random_task(&mut seed);
        }
        let start = (check % count as i64) as usize;
        for i in 0..count {
            check = (check * 31 + find_minimum_time(&lists[(start + i) % count]) + pass) % 1000000007;
        }
    }
    println!("60 passes over 4 lists of 2000 tasks: checksum {}", check);
}
