// LeetCode #3566 bench -- Rust: the
// star arm (recursive depth-first
// assignment in array order, side A
// before side B, pruning an assignment
// whose side product would exceed
// target, both sides nonempty at the
// leaf) on 20000 cases of n = 12
// generated in the loop from the LCG
// (seed 3566): a mode uniform in 0..2
// -- constructive equal-product groups
// (triples [x * y, x, y] and quadruples
// [a, b * c, b, a * c] with distinct
// elements, shuffled), the same
// construction at target + 1, or
// distinct values uniform in 1..100
// with a target uniform in 1..100000.
// Generation is inside the timed region
// for every implementation. The sink
// folds each boolean result as check =
// (check * 131 + (got as i64) + 1) %
// 1000000007.

fn assign(nums: &[i64], target: i64, i: usize,
        prod_a: i64, prod_b: i64,
        count_a: i64, count_b: i64) -> bool {
    if i == nums.len() {
        return prod_a == target
            && prod_b == target
            && count_a > 0 && count_b > 0;
    }
    let x = nums[i];
    if prod_a <= target / x
            && assign(nums, target, i + 1,
                prod_a * x, prod_b,
                count_a + 1, count_b) {
        return true;
    }
    if prod_b <= target / x
            && assign(nums, target, i + 1,
                prod_a, prod_b * x,
                count_a, count_b + 1) {
        return true;
    }
    false
}

fn check_equal_partitions(nums: &[i64],
        target: i64) -> bool {
    if nums.len() < 2 || target < 1 {
        return false;
    }
    assign(nums, target, 0, 1, 1, 0, 0)
}

fn next_random(seed: &mut i64) -> i64 {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648;
    *seed / 65536
}

fn distinct_from(nums: &[i64],
        elems: &[i64]) -> bool {
    for i in 0..elems.len() {
        if elems[i] > 100 {
            return false;
        }
        for j in 0..elems.len() {
            if i < j && elems[i] == elems[j] {
                return false;
            }
        }
        if nums.contains(&elems[i]) {
            return false;
        }
    }
    true
}

fn constructed_case(seed: &mut i64, n: i64)
        -> (Vec<i64>, i64) {
    let mut nums: Vec<i64> = Vec::new();
    let mut target: i64 = 1;
    let mut rem = n;
    while rem > 0 {
        if rem == 5 {
            nums.push(1);
            rem -= 1;
            continue;
        }
        let size = if rem == 3 || rem == 6 {
            3
        } else if rem == 4 {
            4
        } else if next_random(seed) % 2 == 0 {
            3
        } else {
            4
        };
        let mut elems: Vec<i64> = Vec::new();
        let mut factor: i64 = 1;
        let mut ok = false;
        while !ok {
            if size == 3 {
                let x = 2 + next_random(seed) % 11;
                let y = 2 + next_random(seed) % 11;
                elems = vec![x * y, x, y];
                factor = x * y;
            } else {
                let a = 2 + next_random(seed) % 11;
                let b = 2 + next_random(seed) % 11;
                let c = 2 + next_random(seed) % 5;
                elems = vec![a, b * c, b, a * c];
                factor = a * b * c;
            }
            ok = distinct_from(&nums, &elems);
        }
        for e in &elems {
            nums.push(*e);
        }
        target *= factor;
        rem -= size;
    }
    let mut i = nums.len() as i64 - 1;
    while i > 0 {
        let j = (next_random(seed) % (i + 1))
            as usize;
        nums.swap(i as usize, j);
        i -= 1;
    }
    (nums, target)
}

fn make_case(seed: &mut i64, n: i64)
        -> (Vec<i64>, i64) {
    let mode = next_random(seed) % 3;
    if mode == 2 {
        let mut nums: Vec<i64> = Vec::new();
        while (nums.len() as i64) < n {
            let v = 1 + next_random(seed) % 100;
            if !nums.contains(&v) {
                nums.push(v);
            }
        }
        return (nums,
            1 + next_random(seed) % 100000);
    }
    let (nums, target) =
        constructed_case(seed, n);
    if mode == 1 {
        (nums, target + 1)
    } else {
        (nums, target)
    }
}

fn main() {
    let mut seed: i64 = 3566;
    let mut check: i64 = 0;
    for _case in 0..20000 {
        let (nums, target) =
            make_case(&mut seed, 12);
        let got = check_equal_partitions(
            &nums, target);
        check = (check * 131
            + got as i64 + 1) % 1000000007;
    }
    println!("20000 cases: checksum {}", check);
}
