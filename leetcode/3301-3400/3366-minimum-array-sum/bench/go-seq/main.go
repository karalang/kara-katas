// LeetCode #3366 -- the bench in Go, the ★ arm: a table of the least sum
// so far for each count of halvings and of subtractions spent, each value
// taking one of five ways.
package main

import (
	"fmt"
	"math"
)

func minArraySum(nums []int64, k int64, op1, op2 int) int64 {
	const unset = math.MaxInt64
	table := func() [][]int64 {
		t := make([][]int64, op1+1)
		for a := range t {
			t[a] = make([]int64, op2+1)
			for b := range t[a] {
				t[a][b] = unset
			}
		}
		return t
	}
	best := table()
	best[0][0] = 0
	for _, x := range nums {
		half := (x + 1) / 2
		next := table()
		for a := 0; a < op1+1; a++ {
			for b := 0; b < op2+1; b++ {
				here := best[a][b]
				if here == unset {
					continue
				}
				next[a][b] = min(next[a][b], here+x)
				if a < op1 {
					next[a+1][b] = min(next[a+1][b], here+half)
				}
				if b < op2 && x >= k {
					next[a][b+1] = min(next[a][b+1], here+x-k)
				}
				if a < op1 && b < op2 {
					both := int64(unset)
					if half >= k {
						both = half - k
					}
					if x >= k {
						both = min(both, (x-k+1)/2)
					}
					if both != unset {
						next[a+1][b+1] = min(next[a+1][b+1], here+both)
					}
				}
			}
		}
		best = next
	}
	out := int64(unset)
	for _, row := range best {
		for _, v := range row {
			out = min(out, v)
		}
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 100 values up to 10^5, the constraints' most, drawn once; then 50
	// rounds, the r-th with k = 1000 + 2000 r, op1 = 100 - r % 30 and
	// op2 = 70 + r % 30
	seed := int64(3366)
	const n = 100
	nums := make([]int64, n)
	for i := range nums {
		hi := nextRandom(&seed)
		lo := nextRandom(&seed)
		nums[i] = (hi*32768 + lo) % 100001
	}
	var total, check int64
	for r := 0; r < 50; r++ {
		got := minArraySum(nums, int64(1000+2000*r), 100-r%30, 70+r%30)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("50 rounds over 100 values: sum %d, checksum %d\n", total, check)
}
