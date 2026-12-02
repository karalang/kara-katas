// LeetCode #2974: Minimum Number Game -- the bench twin of game.kara: the
// numbers sorted with each pair swapped.

fn number_game(nums: &Vec<i64>) -> Vec<i64> {
    let mut arr = nums.clone();
    arr.sort();
    let mut i = 0;
    while i < arr.len() {
        arr.swap(i, i + 1);
        i += 2;
    }
    arr
}

static mut SEED: i64 = 2974;

fn next_random() -> i64 {
    unsafe {
        SEED = (SEED * 1103515245 + 12345) % 2147483648;
        SEED / 65536
    }
}

fn main() {
    let (count, rounds) = (100000, 10i64);
    let mut cases: Vec<Vec<i64>> = Vec::new();
    for _ in 0..count {
        cases.push((0..100).map(|_| 1 + next_random() % 100).collect());
    }
    let mut check = 0i64;
    for round in 0..rounds {
        for nums in &cases {
            let arr = number_game(nums);
            check = (check * 31 + arr[0] * 101 + arr[99] + round) % 1000000007;
        }
    }
    println!("{} lists of 100 numbers, {} rounds: checksum {}", count, rounds, check);
}
