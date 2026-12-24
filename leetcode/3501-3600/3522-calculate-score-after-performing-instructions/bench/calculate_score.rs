// LeetCode #3522 bench -- Rust: the star
// arm (direct simulation with a visited
// flag per instruction) on 50 programs of
// n = 100000 instructions each, generated
// from the LCG (seed 3522, one continuous
// stream across programs): per instruction
// one draw r, r % 10 == 0 is a "jump" of
// +1..+3 (1 + (r / 10) % 3), otherwise an
// "add" of (r % 21) - 10 -- so about 90%
// adds and the executed path runs to
// roughly 91000 of the 100000 instructions
// before leaving the array. Generation is
// inside the timed region for every
// implementation; each program's score is
// folded into the checksum.

fn calculate_score(instructions: &[&str],
        values: &[i64]) -> i64 {
    let n = instructions.len() as i64;
    let mut visited = vec![false; instructions.len()];
    let mut i: i64 = 0;
    let mut score: i64 = 0;
    while i >= 0 && i < n && !visited[i as usize] {
        visited[i as usize] = true;
        if instructions[i as usize] == "add" {
            score += values[i as usize];
            i += 1;
        } else {
            i += values[i as usize];
        }
    }
    score
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed: i64 = 3522;
    let mut check: i64 = 0;
    for _program in 0..50 {
        let mut instructions: Vec<&str> =
            Vec::with_capacity(100000);
        let mut values: Vec<i64> =
            Vec::with_capacity(100000);
        for _i in 0..100000 {
            let r = next_random(&mut seed);
            if r % 10 == 0 {
                instructions.push("jump");
                values.push(1 + (r / 10) % 3);
            } else {
                instructions.push("add");
                values.push(r % 21 - 10);
            }
        }
        let got = calculate_score(
            &instructions, &values);
        check = (check * 131 + got + 100000)
            % 1000000007;
    }
    println!("50 programs: checksum {}", check);
}
