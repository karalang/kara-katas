// LeetCode #3232 -- Alice takes the side with the larger sum: the
// single-digit numbers or the double-digit ones. She loses only when
// the two sums are equal. O(n)

fn can_alice_win(nums: &Vec<i64>) -> bool {
    let mut single = 0;
    let mut double = 0;
    for &x in nums.iter() {
        if x < 10 {
            single += x;
        } else {
            double += x;
        }
    }
    single != double
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    *seed / 65536
}

fn main() {
    let mut seed = 3232;
    let mut arrays: Vec<Vec<i64>> = Vec::new();
    for _ in 0..20000 {
        let mut nums: Vec<i64> = Vec::new();
        if next_random(&mut seed) % 2 == 0 {
            for _ in 0..100 {
                let v = if next_random(&mut seed) % 2 == 0 { 1 + next_random(&mut seed) % 9 } else { 10 + next_random(&mut seed) % 90 };
                nums.push(v);
            }
        } else {
            let doubles = 1 + next_random(&mut seed) % 4;
            let mut owed = 0;
            for _ in 0..doubles {
                let d = 10 + next_random(&mut seed) % 90;
                nums.push(d);
                owed += d;
            }
            while owed > 0 {
                let s = (5 + next_random(&mut seed) % 5).min(owed);
                nums.push(s);
                owed -= s;
            }
        }
        arrays.push(nums);
    }
    let mut wins = 0;
    let mut check: i64 = 0;
    for _ in 0..50 {
        for nums in arrays.iter() {
            let won = can_alice_win(nums);
            if won {
                wins += 1;
            }
            check = (check * 31 + if won { nums.len() as i64 } else { 1000 }) % 1000000007;
        }
    }
    println!("20000 arrays, 50 rounds: Alice wins {wins}, checksum {check}");
}
