// LeetCode #3529 bench -- Rust: the
// star arm (KMP on both flattenings,
// difference-array marking) on 40 grids
// of 200 x 500 cells over the letters
// a..b drawn by the LCG (seed 3529; an
// 8-letter pattern over a..b is drawn
// first). Generation is inside the
// timed region. The checksum folds in
// each grid's answer as
// check = (check * 131 + answer) %
// 1000000007.

fn kmp_prefix(pattern: &[u8]) -> Vec<i64> {
    let mut pi = vec![0i64; pattern.len()];
    let mut j: i64 = 0;
    for i in 1..pattern.len() {
        while j > 0
            && pattern[i] != pattern[j as usize]
        {
            j = pi[(j - 1) as usize];
        }
        if pattern[i] == pattern[j as usize] {
            j += 1;
        }
        pi[i] = j;
    }
    pi
}

fn kmp_marked(
    text: &[u8],
    pattern: &[u8],
    pi: &[i64],
) -> Vec<bool> {
    let total = text.len();
    let plen = pattern.len();
    let mut diff = vec![0i64; total + 1];
    let mut j: i64 = 0;
    for i in 0..total {
        while j > 0
            && text[i] != pattern[j as usize]
        {
            j = pi[(j - 1) as usize];
        }
        if text[i] == pattern[j as usize] {
            j += 1;
        }
        if j as usize == plen {
            diff[i + 1 - plen] += 1;
            diff[i + 1] -= 1;
            j = pi[(j - 1) as usize];
        }
    }
    let mut marked = vec![false; total];
    let mut cover: i64 = 0;
    for i in 0..total {
        cover += diff[i];
        marked[i] = cover > 0;
    }
    marked
}

fn count_cells(
    grid: &[String],
    pattern: &str,
) -> i64 {
    let rows = grid.len();
    if rows == 0 {
        return 0;
    }
    let cols = grid[0].len();
    let total = rows * cols;
    let plen = pattern.len();
    if cols == 0 || plen == 0 || plen > total {
        return 0;
    }
    let pat = pattern.as_bytes();
    let pi = kmp_prefix(pat);
    let mut horiz_text: Vec<u8> = Vec::new();
    for row in grid {
        horiz_text.extend_from_slice(row.as_bytes());
    }
    let horiz = kmp_marked(&horiz_text, pat, &pi);
    let mut vert_text: Vec<u8> = Vec::new();
    for c in 0..cols {
        for r in 0..rows {
            vert_text.push(grid[r].as_bytes()[c]);
        }
    }
    let vert = kmp_marked(&vert_text, pat, &pi);
    let mut answer: i64 = 0;
    for pos in 0..total {
        let cell = (pos % rows) * cols + pos / rows;
        if horiz[cell] && vert[pos] {
            answer += 1;
        }
    }
    answer
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3529;
    let mut pat_bytes: Vec<u8> = Vec::new();
    for _ in 0..8 {
        let pick = next_random(&mut seed) % 2;
        pat_bytes.push(97 + pick as u8);
    }
    let pattern =
        String::from_utf8(pat_bytes).unwrap();
    let mut check: i64 = 0;
    for _grid in 0..40 {
        let mut grid: Vec<String> = Vec::new();
        for _row in 0..200 {
            let mut bytes: Vec<u8> = Vec::new();
            for _col in 0..500 {
                let pick =
                    next_random(&mut seed) % 2;
                bytes.push(97 + pick as u8);
            }
            grid.push(
                String::from_utf8(bytes).unwrap(),
            );
        }
        check = (check * 131
            + count_cells(&grid, &pattern))
            % 1000000007;
    }
    println!("40 grids: checksum {}", check);
}
