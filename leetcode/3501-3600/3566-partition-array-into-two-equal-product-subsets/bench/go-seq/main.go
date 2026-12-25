// LeetCode #3566 bench -- Go: the star
// arm (recursive depth-first assignment
// in array order, side A before side B,
// pruning an assignment whose side
// product would exceed target, both
// sides nonempty at the leaf) on 20000
// cases of n = 12 generated in the loop
// from the LCG (seed 3566): a mode
// uniform in 0..2 -- constructive
// equal-product groups (triples [x * y,
// x, y] and quadruples [a, b * c, b, a
// * c] with distinct elements,
// shuffled), the same construction at
// target + 1, or distinct values
// uniform in 1..100 with a target
// uniform in 1..100000. Generation is
// inside the timed region for every
// implementation. The sink folds each
// boolean result as check = (check *
// 131 + (got as i64) + 1) % 1000000007.

package main

import "fmt"

func assign(nums []int64, target, i, prodA,
	prodB, countA, countB int64) bool {
	if i == int64(len(nums)) {
		return prodA == target &&
			prodB == target &&
			countA > 0 && countB > 0
	}
	x := nums[i]
	if prodA <= target/x &&
		assign(nums, target, i+1, prodA*x,
			prodB, countA+1, countB) {
		return true
	}
	if prodB <= target/x &&
		assign(nums, target, i+1, prodA,
			prodB*x, countA, countB+1) {
		return true
	}
	return false
}

func checkEqualPartitions(nums []int64,
	target int64) bool {
	if len(nums) < 2 || target < 1 {
		return false
	}
	return assign(nums, target, 0, 1, 1, 0, 0)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func contains(nums []int64, v int64) bool {
	for _, x := range nums {
		if x == v {
			return true
		}
	}
	return false
}

func distinctFrom(nums, elems []int64) bool {
	for i := range elems {
		if elems[i] > 100 {
			return false
		}
		for j := range elems {
			if i < j && elems[i] == elems[j] {
				return false
			}
		}
		if contains(nums, elems[i]) {
			return false
		}
	}
	return true
}

func constructedCase(seed *int64,
	n int64) ([]int64, int64) {
	var nums []int64
	var target int64 = 1
	rem := n
	for rem > 0 {
		if rem == 5 {
			nums = append(nums, 1)
			rem--
			continue
		}
		var size int64
		if rem == 3 || rem == 6 {
			size = 3
		} else if rem == 4 {
			size = 4
		} else if nextRandom(seed)%2 == 0 {
			size = 3
		} else {
			size = 4
		}
		var elems []int64
		var factor int64 = 1
		ok := false
		for !ok {
			if size == 3 {
				x := 2 + nextRandom(seed)%11
				y := 2 + nextRandom(seed)%11
				elems = []int64{x * y, x, y}
				factor = x * y
			} else {
				a := 2 + nextRandom(seed)%11
				b := 2 + nextRandom(seed)%11
				c := 2 + nextRandom(seed)%5
				elems = []int64{a, b * c, b,
					a * c}
				factor = a * b * c
			}
			ok = distinctFrom(nums, elems)
		}
		nums = append(nums, elems...)
		target *= factor
		rem -= size
	}
	for i := int64(len(nums)) - 1; i > 0; i-- {
		j := nextRandom(seed) % (i + 1)
		nums[i], nums[j] = nums[j], nums[i]
	}
	return nums, target
}

func makeCase(seed *int64,
	n int64) ([]int64, int64) {
	mode := nextRandom(seed) % 3
	if mode == 2 {
		var nums []int64
		for int64(len(nums)) < n {
			v := 1 + nextRandom(seed)%100
			if !contains(nums, v) {
				nums = append(nums, v)
			}
		}
		return nums,
			1 + nextRandom(seed)%100000
	}
	nums, target := constructedCase(seed, n)
	if mode == 1 {
		target++
	}
	return nums, target
}

func main() {
	var seed int64 = 3566
	var check int64
	for c := 0; c < 20000; c++ {
		nums, target := makeCase(&seed, 12)
		var got int64
		if checkEqualPartitions(nums, target) {
			got = 1
		}
		check = (check*131 + got + 1) %
			1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n",
		check)
}
