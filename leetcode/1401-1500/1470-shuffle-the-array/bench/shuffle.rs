fn shuffle(nums: &[i32], n: i32) -> Vec<i32> {
    let n = n as usize;
    let mut out = Vec::new();
    for i in 0..n {
        out.push(nums[i]);
        out.push(nums[i + n]);
    }
    out
}

static mut SEED: i64 = 1470;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let mut arrays: Vec<Vec<i32>> = Vec::new();
    for _ in 0..1000 {
        let nums: Vec<i32> = (0..1000).map(|_| (1 + next_random() % 1000) as i32).collect();
        arrays.push(nums);
    }
    let mut check: i64 = 0;
    for pass in 0..200i64 {
        for p in 0..1000 {
            let k = (check % 1000) as usize;
            arrays[p][k] = (1 + (check / 7) % 1000) as i32;
            let got = shuffle(&arrays[p], 500);
            let mut s: i64 = 0;
            for (j, &x) in got.iter().enumerate() {
                s += x as i64 * (j as i64 + 1);
            }
            check = (check * 31 + s + pass) % 1000000007;
        }
    }
    println!("200 passes over 1000 arrays of 1000 values: checksum {}", check);
}
