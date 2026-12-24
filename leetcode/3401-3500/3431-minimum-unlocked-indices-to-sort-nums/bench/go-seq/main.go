// LeetCode #3431 bench -- Go: the star arm (the
// two gate intervals; Go has no position /
// rposition, so the endpoints and the tally are
// index loops) on 200 arrays from the LCG, each
// 25000 values -- 1/2 in the first half, 2/3 in the
// second, so no 3 sits before a 1 and every answer
// is a real count -- with random locked bits. The
// checksum folds in each answer. Generation is
// inside the timed region.
package main

import "fmt"

func minUnlockedIndices(nums []int64, locked []int64) int64 {
	n := int64(len(nums))
	first2, last1, first3, last2 := n, int64(-1), n, int64(-1)
	for i, x := range nums {
		if x == 2 && first2 == n {
			first2 = int64(i)
		}
		if x == 1 {
			last1 = int64(i)
		}
		if x == 3 && first3 == n {
			first3 = int64(i)
		}
		if x == 2 {
			last2 = int64(i)
		}
	}
	if first3 < last1 {
		return -1
	}
	var ans int64
	for i, s := range locked {
		j := int64(i)
		if s == 1 && ((j >= first2 && j < last1) || (j >= first3 && j < last2)) {
			ans++
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3431
	var check int64
	for q := 0; q < 200; q++ {
		nums := make([]int64, 0, 25000)
		locked := make([]int64, 0, 25000)
		for i := 0; i < 25000; i++ {
			if i < 12500 {
				nums = append(nums, 1+nextRandom(&seed)%2)
			} else {
				nums = append(nums, 2+nextRandom(&seed)%2)
			}
			locked = append(locked, nextRandom(&seed)%2)
		}
		got := minUnlockedIndices(nums, locked)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 queries: checksum %d\n", check)
}
