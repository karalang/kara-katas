// LeetCode #3283 -- the bench, in Rust, the same as pawns.kara: knight
// distances by breadth-first search from every pawn and the start, then
// the game over the set of pawns taken and the pawn the knight stands on,
// Alice taking the longest and Bob the shortest, remembered in a table.
use std::collections::VecDeque;

const STEPS: [(i64, i64); 8] = [(1, 2), (2, 1), (2, -1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2)];

fn knight_distances(x: i64, y: i64) -> Vec<i64> {
    let mut distance = vec![-1i64; 2500];
    let mut queue: VecDeque<(i64, i64)> = VecDeque::new();
    distance[(x * 50 + y) as usize] = 0;
    queue.push_back((x, y));
    while let Some((cx, cy)) = queue.pop_front() {
        for &(dx, dy) in STEPS.iter() {
            let (nx, ny) = (cx + dx, cy + dy);
            if nx >= 0 && nx < 50 && ny >= 0 && ny < 50 && distance[(nx * 50 + ny) as usize] < 0 {
                distance[(nx * 50 + ny) as usize] = distance[(cx * 50 + cy) as usize] + 1;
                queue.push_back((nx, ny));
            }
        }
    }
    distance
}

fn play(mask: usize, at: usize, gap: &Vec<Vec<i64>>, memo: &mut Vec<Vec<i64>>) -> i64 {
    let n = gap.len() - 1;
    if mask == (1 << n) - 1 {
        return 0;
    }
    if memo[mask][at] >= 0 {
        return memo[mask][at];
    }
    let alice = mask.count_ones() % 2 == 0;
    let mut best = if alice { 0 } else { i64::MAX };
    for next in 0..n {
        if mask >> next & 1 == 0 {
            let total = gap[at][next] + play(mask | 1 << next, next, gap, memo);
            best = if alice { best.max(total) } else { best.min(total) };
        }
    }
    memo[mask][at] = best;
    best
}

fn max_moves(kx: i64, ky: i64, positions: &Vec<Vec<i64>>) -> i64 {
    let n = positions.len();
    let mut points: Vec<(i64, i64)> = positions.iter().map(|p| (p[0], p[1])).collect();
    points.push((kx, ky));
    let mut gap: Vec<Vec<i64>> = Vec::new();
    for &(x, y) in points.iter() {
        let distance = knight_distances(x, y);
        gap.push(points.iter().map(|&(px, py)| distance[(px * 50 + py) as usize]).collect());
    }
    let mut memo = vec![vec![-1i64; n + 1]; 1 << n];
    play(0, n, &gap, &mut memo)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn pawns_of(count: usize, kx: i64, ky: i64, seed: &mut i64) -> Vec<Vec<i64>> {
    let mut taken = vec![false; 2500];
    taken[(kx * 50 + ky) as usize] = true;
    let mut pawns: Vec<Vec<i64>> = Vec::new();
    while pawns.len() < count {
        let cell = next_random(seed) % 2500;
        if !taken[cell as usize] {
            taken[cell as usize] = true;
            pawns.push(vec![cell / 50, cell % 50]);
        }
    }
    pawns
}

fn main() {
    // 6 boards of 15 pawns, the constraints' most, with the knight placed
    // at random, all drawn before any is answered
    let mut seed = 3283i64;
    let mut boards: Vec<(i64, i64, Vec<Vec<i64>>)> = Vec::new();
    for _ in 0..6 {
        let kx = next_random(&mut seed) % 50;
        let ky = next_random(&mut seed) % 50;
        let pawns = pawns_of(15, kx, ky, &mut seed);
        boards.push((kx, ky, pawns));
    }
    let mut total = 0i64;
    let mut check = 0i64;
    for (kx, ky, pawns) in boards.iter() {
        let moves = max_moves(*kx, *ky, pawns);
        total += moves;
        check = (check * 31 + moves) % 1000000007;
    }
    println!("6 boards of 15 pawns: move sum {}, checksum {}", total, check);
}
