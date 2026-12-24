// LeetCode #2647 bench -- Rust mirror of the star arm
// on 16 triangles of side 800..1000 from the LCG at
// seed 2647, folded into the same checksum.

fn color_red(n: i64) -> Vec<[i64; 2]> {
    let mut ans: Vec<[i64; 2]> = Vec::new();
    ans.push([1, 1]);
    let mut i = 2;
    while i <= n {
        let phase = (n - i) % 4;
        if phase == 0 {
            let mut j = 1;
            while j <= 2 * i - 1 {
                ans.push([i, j]);
                j += 2;
            }
        } else if phase == 1 {
            ans.push([i, 2]);
        } else if phase == 2 {
            let mut j = 3;
            while j <= 2 * i - 1 {
                ans.push([i, j]);
                j += 2;
            }
        } else {
            ans.push([i, 1]);
        }
        i += 1;
    }
    ans
}

fn fold(check: i64, got: i64) -> i64 {
    (check * 131 + got) % 1000000007
}

fn main() {
    let mut seed: i64 = 2647;
    let mut check: i64 = 0;
    for _ in 0..16 {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        let n = seed / 65536 % 201 + 800;
        let ans = color_red(n);
        check = fold(fold(check, n), ans.len() as i64);
        for cell in ans.iter() {
            check = fold(fold(check, cell[0]), cell[1]);
        }
    }
    println!("16 random cases: checksum {}", check);
}
