// LeetCode #1991 bench: ten arrays of 100 values from -1000 to 1000
// drawn once, each with a middle made at a random place; then 1000000 calls
// of the ★ arm, each on an array the checksum so far picks with one value
// punched to one the checksum picks.

package main

import "fmt"

func findMiddleIndex(nums []int64) int64 {
	// the sum to the left of each place kept as the walk goes, and the sum
	// to its right the total less that and the place's own value; the
	// first place where the two agree
	var total int64
	for _, v := range nums {
		total += v
	}
	var left int64
	for i, v := range nums {
		if left == total-left-v {
			return int64(i)
		}
		left += v
	}
	return -1
}

var seed int64 = 1991

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	sets := [][]int64{}
	for s := 0; s < 10; s++ {
		nums := make([]int64, 100)
		for i := range nums {
			nums[i] = nextRandom()%2001 - 1000
		}
		// a middle at place m: the last value set so that the right side's
		// sum matches the left's, when that stays within 1000
		m := nextRandom() % 99
		var last int64
		for i := int64(0); i < m; i++ {
			last += nums[i]
		}
		for i := m + 1; i < 99; i++ {
			last -= nums[i]
		}
		if last >= -1000 && last <= 1000 {
			nums[99] = last
		}
		sets = append(sets, nums)
	}
	var check int64
	for c := 0; c < 1000000; c++ {
		k, place := check%10, check%100
		old := sets[k][place]
		sets[k][place] = check%2001 - 1000
		check = (check*31 + findMiddleIndex(sets[k]) + 2) % 1000000007
		sets[k][place] = old
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
