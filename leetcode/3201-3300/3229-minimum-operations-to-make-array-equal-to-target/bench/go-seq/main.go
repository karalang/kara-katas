// LeetCode #3229 -- work on the differences d = target - nums. One
// operation moves a stretch of d by 1 toward 0, so where d keeps its
// sign a place can ride the operations of its left neighbour and pays
// only what it rises above it; where the sign turns, or at the start,
// it pays its whole size. One pass. O(n)
package main

import "fmt"

func abs64(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func minimumOperations(nums, target []int64) int64 {
	var total, previous int64
	for i := range nums {
		d := target[i] - nums[i]
		if (d > 0 && previous > 0) || (d < 0 && previous < 0) {
			total += max(abs64(d)-abs64(previous), 0)
		} else {
			total += abs64(d)
		}
		previous = d
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3229)
	type pair struct{ nums, target []int64 }
	pairs := make([]pair, 0, 10)
	for p := 0; p < 10; p++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = 50000000 + nextRandom(&seed)%1000
		}
		target := make([]int64, 0, 100000)
		var lean int64
		for i := 0; i < 100000; i++ {
			if nextRandom(&seed)%50 == 0 {
				lean = nextRandom(&seed)%2000 - 1000
			}
			target = append(target, nums[i]+lean+nextRandom(&seed)%200-100)
		}
		pairs = append(pairs, pair{nums, target})
	}
	var total, check int64
	for r := 0; r < 25; r++ {
		for _, p := range pairs {
			ops := minimumOperations(p.nums, p.target)
			total += ops
			check = (check*31 + ops) % 1000000007
		}
	}
	fmt.Printf("10 pairs of 100000 values, 25 rounds: operation sum %d, checksum %d\n", total, check)
}
