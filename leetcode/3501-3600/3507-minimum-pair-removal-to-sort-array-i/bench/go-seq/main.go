// LeetCode #3507 bench -- Go: the star arm
// (while some adjacent pair is out of order,
// merge the leftmost minimum-sum adjacent
// pair, found by a strict-< scan, and remove
// the right element) on 6000 random cases of
// 50 values in -1000..=1000 from the LCG (seed
// 3507). Generation is inside the timed
// region. The checksum folds in each answer.
package main

import "fmt"

func minimumPairRemoval(nums []int64) int64 {
	a := make([]int64, len(nums))
	copy(a, nums)
	var ops int64
	for {
		sorted := true
		for i := 0; i+1 < len(a); i++ {
			if a[i] > a[i+1] {
				sorted = false
				break
			}
		}
		if sorted {
			return ops
		}
		bestI := 0
		best := a[0] + a[1]
		for i := 1; i+1 < len(a); i++ {
			s := a[i] + a[i+1]
			if s < best {
				best = s
				bestI = i
			}
		}
		a[bestI] = best
		a = append(a[:bestI+1], a[bestI+2:]...)
		ops++
	}
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3507
	var check int64
	for c := 0; c < 6000; c++ {
		nums := make([]int64, 50)
		for i := range nums {
			nums[i] = -1000 + nextRandom(&seed)%2001
		}
		got := minimumPairRemoval(nums)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("6000 random cases: checksum %d\n", check)
}
