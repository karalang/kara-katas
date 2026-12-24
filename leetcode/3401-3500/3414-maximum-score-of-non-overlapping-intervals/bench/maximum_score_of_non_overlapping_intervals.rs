// LeetCode #3414 bench -- Rust: the star arm (sort by
// start, suffix DP over exactly-k states with a
// binary-searched jump past each interval's end) on
// 6 queries from the LCG, each 50000 intervals (the
// constraint maximum) whose starts advance 1..1000 at
// a time, with length 1..100000 -- so each interval
// overlaps roughly its next two hundred neighbours --
// and weight 1..1000000, then reversed so the sort
// has work to do. The checksum folds in each answer
// list (its length, then each index, offset by one).
// Generation is inside the timed region.

fn insert_sorted(list: &[i64], x: i64) -> Vec<i64> {
    let mut out = list.to_vec();
    let pos = out.partition_point(|&y| y < x);
    out.insert(pos, x);
    out
}

fn maximum_weight(intervals: &[(i64, i64, i64)]) -> Vec<i64> {
    let n = intervals.len();
    let mut seg: Vec<(i64, i64, i64, i64)> = intervals
        .iter()
        .enumerate()
        .map(|(i, s)| (s.0, s.1, i as i64, s.2))
        .collect();
    seg.sort();
    let starts: Vec<i64> = seg.iter().map(|s| s.0).collect();
    // flat states: index i * 5 + k
    let mut score: Vec<i64> = vec![-1; (n + 1) * 5];
    let mut pick: Vec<Vec<i64>> = vec![Vec::new(); (n + 1) * 5];
    for i in 0..=n {
        score[i * 5] = 0;
    }
    for i in (0..n).rev() {
        let (_l, r, idx, w) = seg[i];
        let nxt = starts.partition_point(|&s| s <= r);
        for k in 1..=4 {
            let mut best = score[(i + 1) * 5 + k];
            let mut best_pick = pick[(i + 1) * 5 + k].clone();
            let sub = score[nxt * 5 + k - 1];
            if sub >= 0 {
                let cand = sub + w;
                let cand_pick = insert_sorted(&pick[nxt * 5 + k - 1], idx);
                if cand > best || (cand == best && cand_pick < best_pick) {
                    best = cand;
                    best_pick = cand_pick;
                }
            }
            score[i * 5 + k] = best;
            pick[i * 5 + k] = best_pick;
        }
    }
    let mut ans: Vec<i64> = Vec::new();
    let mut ans_score = -1;
    for k in 0..=4 {
        let s = score[k];
        if s > ans_score || (s == ans_score && pick[k] < ans) {
            ans_score = s;
            ans = pick[k].clone();
        }
    }
    ans
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3414;
    let mut check: i64 = 0;
    for _ in 0..6 {
        let mut intervals: Vec<(i64, i64, i64)> = Vec::new();
        let mut x = 1;
        for _i in 0..50000 {
            let len = 1 + next_random(&mut seed) % 100000;
            let w = 1 + next_random(&mut seed) % 1000000;
            let gap = 1 + next_random(&mut seed) % 1000;
            intervals.push((x, x + len - 1, w));
            x += gap;
        }
        intervals.reverse();
        let ans = maximum_weight(&intervals);
        check = (check * 131 + ans.len() as i64 + 1) % 1000000007;
        for idx in ans.iter() {
            check = (check * 131 + idx + 1) % 1000000007;
        }
    }
    println!("6 queries: checksum {}", check);
}
