// LeetCode #1940 bench -- Rust: the star arm (k-way pointers) on
// 30 rounds of 8 sorted arrays over the candidates 0..20000: every
// 10th value is planted in all 8 arrays and each other candidate is
// kept when its LCG draw is even, so each array holds about 11000
// values and the common subsequence holds the 2000 planted values
// plus whatever filler all 8 arrays happened to keep. Each round's
// result (length, then elements) folds into the checksum.
fn longest_common_subsequence(arrays: &[Vec<i64>]) -> Vec<i64> {
    let k = arrays.len();
    let mut out: Vec<i64> = Vec::new();
    if k == 0 {
        return out;
    }
    let mut ptr: Vec<usize> = vec![0; k];
    loop {
        let mut top: i64 = 0;
        let mut started = false;
        for i in 0..k {
            if ptr[i] >= arrays[i].len() {
                return out;
            }
            let head = arrays[i][ptr[i]];
            if !started || head > top {
                top = head;
            }
            started = true;
        }
        let mut all_equal = true;
        for i in 0..k {
            if arrays[i][ptr[i]] < top {
                ptr[i] += 1;
                all_equal = false;
            }
        }
        if all_equal {
            out.push(top);
            for p in ptr.iter_mut() {
                *p += 1;
            }
        }
    }
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn bench_case(seed: &mut i64) -> Vec<Vec<i64>> {
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..8 {
        let mut a: Vec<i64> = Vec::new();
        for v in 0..20000 {
            let r = next_random(seed);
            if v % 10 == 0 || r % 2 == 0 {
                a.push(v);
            }
        }
        arrays.push(a);
    }
    arrays
}

fn main() {
    let mut seed: i64 = 1940;
    let mut check: i64 = 0;
    for _ in 0..30 {
        let result = longest_common_subsequence(&bench_case(&mut seed));
        check = (check * 131 + result.len() as i64) % 1000000007;
        for x in result.iter() {
            check = (check * 131 + x) % 1000000007;
        }
    }
    println!("30 rounds of 8 sorted arrays over 0..20000: checksum {}", check);
}
