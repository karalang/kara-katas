// Bench for LeetCode #3595: the star arm on
// 200 cases of n = 30000, generated in the
// loop: for case c the once value is
// -1500000000 + c, the twice value is
// 1500000000 - c, and 9999 thrice values
// i * 100003 - 500000000 + 17 * c for i in
// 0..9999 (a range disjoint from both
// exceptional values) are interleaved by
// thirds -- value(i), value(i + 3333 mod
// 9999), value(i + 6666 mod 9999) -- so the
// three copies of each thrice value sit a
// third of the array apart. Generation is
// inside the timed region for every
// implementation. The sink folds every
// answer pair as check = (check * 131 + 3)
// % 1000000007 and then, per value, check =
// (check * 131 + (value & 4294967295) %
// 1000000007) % 1000000007, and prints
// "200 cases: checksum N".

fn to_signed32(pattern: i64) -> i64 {
    if pattern >= 2147483648 {
        pattern - 4294967296
    } else {
        pattern
    }
}

fn once_twice(nums: &[i64]) -> Vec<i64> {
    let mut ones: i64 = 0;
    let mut twos: i64 = 0;
    for x in nums.iter() {
        let u = *x & 4294967295;
        let new_ones = (ones ^ u) & !twos;
        twos = (twos ^ u) & !new_ones;
        ones = new_ones;
    }
    let diff = ones | twos;
    if diff == 0 {
        return vec![0, 0];
    }
    let mut bit: i64 = 1;
    while (diff & bit) == 0 {
        bit <<= 1;
    }
    let a_in_one = (ones & bit) != 0;
    let mut ones0: i64 = 0;
    let mut twos0: i64 = 0;
    let mut ones1: i64 = 0;
    let mut twos1: i64 = 0;
    for x in nums.iter() {
        let u = *x & 4294967295;
        if (u & bit) != 0 {
            let new_ones = (ones1 ^ u) & !twos1;
            twos1 = (twos1 ^ u) & !new_ones;
            ones1 = new_ones;
        } else {
            let new_ones = (ones0 ^ u) & !twos0;
            twos0 = (twos0 ^ u) & !new_ones;
            ones0 = new_ones;
        }
    }
    let part0 = to_signed32(ones0 | twos0);
    let part1 = to_signed32(ones1 | twos1);
    if a_in_one {
        vec![part1, part0]
    } else {
        vec![part0, part1]
    }
}

fn value(i: i64, c: i64) -> i64 {
    i * 100003 - 500000000 + 17 * c
}

fn main() {
    let mut check: i64 = 0;
    for c in 0..200i64 {
        let mut nums: Vec<i64> = vec![
            -1500000000 + c,
            1500000000 - c,
            1500000000 - c,
        ];
        for i in 0..9999i64 {
            nums.push(value(i, c));
            nums.push(value((i + 3333) % 9999, c));
            nums.push(value((i + 6666) % 9999, c));
        }
        let got = once_twice(&nums);
        check = (check * 131 + 3) % 1000000007;
        for v in got.iter() {
            check = (check * 131
                + (*v & 4294967295) % 1000000007)
                % 1000000007;
        }
    }
    println!("200 cases: checksum {}", check);
}
