// LeetCode #1826 bench -- Rust: the ★ arm (first difference, both
// hypotheses) on 200 rounds of 100000 values from 0 to 100, drawn
// from the LCG, the dropped value at position 99990 and the faulty
// sensor alternating each round.

fn bad_sensor(sensor1: &[i32], sensor2: &[i32]) -> i32 {
    let n = sensor1.len();
    let mut i = 0;
    while i < n && sensor1[i] == sensor2[i] {
        i += 1;
    }
    if i == n {
        return -1;
    }
    let hyp1 = (i..n - 1).all(|k| sensor1[k] == sensor2[k + 1]);
    let hyp2 = (i..n - 1).all(|k| sensor2[k] == sensor1[k + 1]);
    if hyp1 && !hyp2 {
        1
    } else if hyp2 && !hyp1 {
        2
    } else {
        -1
    }
}

fn main() {
    let mut seed: i64 = 1826;
    let mut check: i64 = 0;
    for round in 0..200 {
        let mut truth = Vec::with_capacity(100001);
        for _ in 0..100001 {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            truth.push(((seed / 65536) % 101) as i32);
        }
        let faulty_arr: Vec<i32> = (0..100000)
            .map(|k| if k < 99990 { truth[k] } else { truth[k + 1] })
            .collect();
        let other = truth[..100000].to_vec();
        let (s1, s2) = if round % 2 == 0 {
            (faulty_arr, other)
        } else {
            (other, faulty_arr)
        };
        check = (check * 131 + bad_sensor(&s1, &s2) as i64 + 2) % 1000000007;
    }
    println!("200 rounds of 100000 numbers: checksum {}", check);
}
