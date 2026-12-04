fn get_strongest(arr: &[i32], k: i32) -> Vec<i32> {
    let mut sorted = arr.to_vec();
    sorted.sort();
    let m = sorted[(sorted.len() - 1) / 2];
    let mut lo = 0;
    let mut hi = sorted.len() - 1;
    let mut out = Vec::new();
    while out.len() < k as usize {
        if m - sorted[lo] > sorted[hi] - m {
            out.push(sorted[lo]);
            lo += 1;
        } else {
            out.push(sorted[hi]);
            hi -= 1;
        }
    }
    out
}

static mut SEED: i64 = 1471;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let mut arrays: Vec<Vec<i32>> = Vec::new();
    for _ in 0..100 {
        let arr: Vec<i32> = (0..10000).map(|_| (next_random() % 200001 - 100000) as i32).collect();
        arrays.push(arr);
    }
    let mut check: i64 = 0;
    for pass in 0..20i64 {
        for p in 0..100 {
            let i = (check % 10000) as usize;
            arrays[p][i] = (check / 7 % 200001 - 100000) as i32;
            let got = get_strongest(&arrays[p], 5000);
            let mut s: i64 = 0;
            for &x in got.iter() {
                let v = x as i64 + 200000;
                s += v * v;
            }
            check = (check * 31 + s % 1000000007 + pass) % 1000000007;
        }
    }
    println!("20 passes over 100 arrays of 10^4 values: checksum {}", check);
}
