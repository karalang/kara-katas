// Mirror of moves.kara (the ★ arm) and its bench.
use std::collections::HashSet;

// the moves along one axis: the running surplus of rooks over lines
fn spread(lines: &[i64], n: usize) -> i64 {
    let mut count = vec![0i64; n];
    for &line in lines {
        count[line as usize] += 1;
    }
    let mut surplus: i64 = 0;
    let mut moves: i64 = 0;
    for line in 0..n {
        surplus += count[line] - 1;
        moves += surplus.abs();
    }
    moves
}

fn min_moves(rooks: &[[i64; 2]]) -> i64 {
    let n = rooks.len();
    let rows: Vec<i64> = rooks.iter().map(|rook| rook[0]).collect();
    let columns: Vec<i64> = rooks.iter().map(|rook| rook[1]).collect();
    spread(&rows, n) + spread(&columns, n)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3189;
    let mut boards: Vec<Vec<[i64; 2]>> = Vec::new();
    for _ in 0..200 {
        let mut taken: HashSet<i64> = HashSet::new();
        let mut rooks: Vec<[i64; 2]> = Vec::new();
        while rooks.len() < 500 {
            let r = next_random(&mut seed) * 32768;
            let cell = (r + next_random(&mut seed)) % 250000;
            if taken.insert(cell) {
                rooks.push([cell / 500, cell % 500]);
            }
        }
        boards.push(rooks);
    }
    let mut total: i64 = 0;
    let mut check: i64 = 0;
    for _ in 0..200 {
        for rooks in boards.iter() {
            let moves = min_moves(rooks);
            total += moves;
            check = (check * 31 + moves) % 1000000007;
        }
    }
    println!("200 boards of 500 rooks, 200 rounds: moves sum {}, checksum {}", total, check);
}
