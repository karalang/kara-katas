// LeetCode #1964 bench: ten lists of 10^5 random heights of 1 to 10^7
// drawn once; then 50 calls of the ★ arm, each on the list the checksum so
// far picks, the answer folded into the checksum.

package main

import "fmt"

func longestObstacleCourseAtEachPosition(obstacles []int64) []int64 {
	// `tails[k]` is the smallest last height of a course of `k + 1`
	// obstacles so far; each obstacle goes after the courses whose last
	// height is at most its own, found by a binary search for the first
	// tail above it, which it replaces or which it adds
	var tails []int64
	answer := make([]int64, 0)
	for _, x := range obstacles {
		lo, hi := 0, len(tails)
		for lo < hi {
			mid := (lo + hi) / 2
			if tails[mid] <= x {
				lo = mid + 1
			} else {
				hi = mid
			}
		}
		if lo == len(tails) {
			tails = append(tails, x)
		} else {
			tails[lo] = x
		}
		answer = append(answer, int64(lo)+1)
	}
	return answer
}

var seed int64 = 1964

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 10)
	for k := range lists {
		o := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			hi := nextRandom()
			o = append(o, 1+(hi*32768+nextRandom())%10000000)
		}
		lists[k] = o
	}
	var check int64
	for r := 0; r < 50; r++ {
		a := longestObstacleCourseAtEachPosition(lists[check%10])
		for _, x := range a {
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("50 calls: checksum %d\n", check)
}
