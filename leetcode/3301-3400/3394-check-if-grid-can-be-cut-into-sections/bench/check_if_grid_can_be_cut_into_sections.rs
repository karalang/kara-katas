// LeetCode #3394 bench -- Rust: the star arm (sort the
// intervals projected onto each axis, sweep for two gaps)
// on 6000 random domino tilings of a 30 x 30 grid from the
// LCG: cells are scanned in order and each empty cell takes
// a domino in a random direction when it fits, the other
// direction when it does not, or a unit square when neither
// does. Most tilings block every pair of cuts, so both axes
// are sorted and swept in full. The checksum folds in each
// answer.

fn can_cut(rectangles: &[[i64; 4]], lo: usize, hi: usize) -> bool {
    let mut intervals: Vec<(i64, i64)> =
        rectangles.iter().map(|r| (r[lo], r[hi])).collect();
    intervals.sort();
    if intervals.is_empty() {
        return false;
    }
    let mut furthest = intervals[0].1;
    let mut cuts = 0;
    for &(start, end) in &intervals[1..] {
        if start >= furthest {
            cuts += 1;
            if cuts >= 2 {
                return true;
            }
        }
        if end > furthest {
            furthest = end;
        }
    }
    false
}

fn check_valid_cuts(_n: i64, rectangles: &[[i64; 4]]) -> bool {
    can_cut(rectangles, 0, 2) || can_cut(rectangles, 1, 3)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn random_tiling(seed: &mut i64) -> Vec<[i64; 4]> {
    let g: i64 = 30;
    let mut occupied = vec![false; (g * g) as usize];
    let mut rectangles: Vec<[i64; 4]> = Vec::new();
    for y in 0..g {
        for x in 0..g {
            if occupied[(y * g + x) as usize] {
                continue;
            }
            let horizontal = next_random(seed) % 2 == 0;
            if horizontal && x + 1 < g && !occupied[(y * g + x + 1) as usize] {
                occupied[(y * g + x) as usize] = true;
                occupied[(y * g + x + 1) as usize] = true;
                rectangles.push([x, y, x + 2, y + 1]);
            } else if !horizontal && y + 1 < g
                && !occupied[((y + 1) * g + x) as usize]
            {
                occupied[(y * g + x) as usize] = true;
                occupied[((y + 1) * g + x) as usize] = true;
                rectangles.push([x, y, x + 1, y + 2]);
            } else if x + 1 < g && !occupied[(y * g + x + 1) as usize] {
                occupied[(y * g + x) as usize] = true;
                occupied[(y * g + x + 1) as usize] = true;
                rectangles.push([x, y, x + 2, y + 1]);
            } else if y + 1 < g && !occupied[((y + 1) * g + x) as usize] {
                occupied[(y * g + x) as usize] = true;
                occupied[((y + 1) * g + x) as usize] = true;
                rectangles.push([x, y, x + 1, y + 2]);
            } else {
                occupied[(y * g + x) as usize] = true;
                rectangles.push([x, y, x + 1, y + 1]);
            }
        }
    }
    rectangles
}

fn main() {
    let mut seed: i64 = 3394;
    let mut check: i64 = 0;
    for _ in 0..6000 {
        let rectangles = random_tiling(&mut seed);
        check = (check * 131
            + if check_valid_cuts(30, &rectangles) { 1 } else { 0 })
            % 1000000007;
    }
    println!("6000 random cases: checksum {}", check);
}
