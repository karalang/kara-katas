// LeetCode #3476 bench -- Rust: the star arm (sort the
// workers and the (skill, profit) pairs, sweep skill
// by skill, add the largest untaken profit for the
// additional worker) on 20 random cases of 100000
// workers and 100000 tasks from the LCG, skills in
// 1..1000 and profits in 1..1000000000, at the
// constraint maximum for both counts. The checksum
// folds in each answer.

fn max_profit(workers: &[i64], tasks: &[(i64, i64)]) -> i64 {
    let mut ws: Vec<i64> = workers.to_vec();
    ws.sort_unstable();
    let mut pairs: Vec<(i64, i64)> = tasks.to_vec();
    pairs.sort_by(|a, b| {
        if a.0 != b.0 { a.0.cmp(&b.0) } else { b.1.cmp(&a.1) }
    });
    let mut total: i64 = 0;
    let mut best_rest: i64 = 0;
    let mut i = 0usize;
    let mut j = 0usize;
    while i < pairs.len() {
        let skill = pairs[i].0;
        while j < ws.len() && ws[j] < skill {
            j += 1;
        }
        let mut hands = 0usize;
        while j + hands < ws.len() && ws[j + hands] == skill {
            hands += 1;
        }
        let mut end = i;
        while end < pairs.len() && pairs[end].0 == skill {
            end += 1;
        }
        let taken = hands.min(end - i);
        for t in i..i + taken {
            total += pairs[t].1;
        }
        if end - i > taken {
            best_rest = best_rest.max(pairs[i + taken].1);
        }
        i = end;
        j += hands;
    }
    total + best_rest
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3476;
    let mut check: i64 = 0;
    for _case in 0..20 {
        let mut workers: Vec<i64> = Vec::new();
        for _i in 0..100000 {
            workers.push(1 + next_random(&mut seed) % 1000);
        }
        let mut tasks: Vec<(i64, i64)> = Vec::new();
        for _i in 0..100000 {
            let skill = 1 + next_random(&mut seed) % 1000;
            let profit = 1 + next_random(&mut seed) % 1000000000;
            tasks.push((skill, profit));
        }
        check = (check * 131 + max_profit(&workers, &tasks))
            % 1000000007;
    }
    println!("20 random cases: checksum {}", check);
}
