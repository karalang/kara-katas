// LeetCode #3531 bench -- Rust: the star
// arm (row and column extents in arrays)
// on 40 cities of n = 1000 with 50000
// buildings each. Buildings are placed
// by a coprime-step permutation of the
// 1000000 cells: cell (start + i *
// 99991) % 1000000 for i in 0..50000,
// with start drawn per city from the LCG
// (seed 3531); 99991 is coprime to
// 1000000, so the cells are distinct.
// Generation is inside the timed region.
// The checksum folds in each city's
// covered count.

fn count_covered_buildings(
    n: i64,
    buildings: &[Vec<i64>],
) -> i64 {
    let mut row_min = vec![n + 1; (n + 1) as usize];
    let mut row_max = vec![0; (n + 1) as usize];
    let mut col_min = vec![n + 1; (n + 1) as usize];
    let mut col_max = vec![0; (n + 1) as usize];
    for b in buildings {
        let x = b[0] as usize;
        let y = b[1] as usize;
        if b[1] < row_min[x] {
            row_min[x] = b[1];
        }
        if b[1] > row_max[x] {
            row_max[x] = b[1];
        }
        if b[0] < col_min[y] {
            col_min[y] = b[0];
        }
        if b[0] > col_max[y] {
            col_max[y] = b[0];
        }
    }
    let mut covered: i64 = 0;
    for b in buildings {
        let x = b[0] as usize;
        let y = b[1] as usize;
        if row_min[x] < b[1]
            && b[1] < row_max[x]
            && col_min[y] < b[0]
            && b[0] < col_max[y]
        {
            covered += 1;
        }
    }
    covered
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn fold_answer(check: i64, answer: i64) -> i64 {
    (check * 131 + answer + 1) % 1000000007
}

fn main() {
    let mut seed: i64 = 3531;
    let mut check: i64 = 0;
    for _city in 0..40 {
        let start = next_random(&mut seed) % 1000000;
        let mut buildings: Vec<Vec<i64>> = Vec::new();
        for i in 0..50000i64 {
            let cell = (start + i * 99991) % 1000000;
            buildings.push(vec![
                cell / 1000 + 1,
                cell % 1000 + 1,
            ]);
        }
        check = fold_answer(
            check,
            count_covered_buildings(1000, &buildings),
        );
    }
    println!("40 cities: checksum {}", check);
}
