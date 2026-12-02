// LeetCode #1847: Closest Room -- the bench in Rust: the ★ arm, a
// `BTreeSet` of the open ids, over 30 calls, each on the first 50000 to
// 99999 of one list of 10^5 rooms, with ids up to 10^7 given out of order
// and sizes up to 10^7, and on 10^4 queries from one list of 10^5, both
// built once, each call's rooms and the place of its queries drawn from the
// checksum so far. Each call is handed its own copy of its rooms and
// queries.
use std::collections::BTreeSet;

fn closest_room(rooms: Vec<Vec<i64>>, queries: Vec<Vec<i64>>) -> Vec<i64> {
    let mut by_size: Vec<usize> = (0..rooms.len()).collect();
    by_size.sort_by_key(|&r| -rooms[r][1]);
    let mut asked: Vec<usize> = (0..queries.len()).collect();
    asked.sort_by_key(|&q| -queries[q][1]);
    let mut open: BTreeSet<i64> = BTreeSet::new();
    let mut answer = vec![-1i64; queries.len()];
    let mut next = 0;
    for &q in asked.iter() {
        let preferred = queries[q][0];
        let least = queries[q][1];
        while next < by_size.len() && rooms[by_size[next]][1] >= least {
            open.insert(rooms[by_size[next]][0]);
            next += 1;
        }
        let below = open.range(..=preferred).next_back();
        let above = open.range(preferred..).next();
        answer[q] = match (below, above) {
            (Some(&b), Some(&a)) => if a - preferred < preferred - b { a } else { b },
            (Some(&b), None) => b,
            (None, Some(&a)) => a,
            (None, None) => -1,
        };
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn wide_random(seed: &mut i64) -> i64 {
    let high = next_random(seed);
    high * 32768 + next_random(seed)
}

fn main() {
    let mut seed = 1847;
    let mut ids: Vec<i64> = Vec::new();
    for i in 0..100000 {
        ids.push(i * 97 + 1 + next_random(&mut seed) % 97);
    }
    for i in (1..100000usize).rev() {
        let j = (wide_random(&mut seed) % (i as i64 + 1)) as usize;
        ids.swap(i, j);
    }
    let mut rooms: Vec<Vec<i64>> = Vec::new();
    for &id in ids.iter() {
        rooms.push(vec![id, 1 + wide_random(&mut seed) % 10000000]);
    }
    let mut queries: Vec<Vec<i64>> = Vec::new();
    for _ in 0..100000 {
        let a = 1 + wide_random(&mut seed) % 10000000;
        let b = 1 + wide_random(&mut seed) % 10000000;
        queries.push(vec![a, b]);
    }
    let mut check: i64 = 0;
    for call in 0..30 {
        let n = (50000 + (check + call) % 50000) as usize;
        let start = ((check * 7 + call) % 90000) as usize;
        let answer = closest_room(rooms[..n].to_vec(), queries[start..start + 10000].to_vec());
        for &a in answer.iter() {
            check = (check * 31 + a + 1) % 1000000007;
        }
    }
    println!("30 calls: checksum {}", check);
}
