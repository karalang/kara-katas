// LeetCode #3149 -- the ★ arm in Go: a table over (the set placed, the
// last placed), filled from the full set down, holds the least cost of
// finishing the cycle back to 0; the answer is read off from 0, each
// time taking the smallest next value that keeps the least.
package main

import (
	"fmt"
	"math"
)

func abs64(v int64) int64 {
	if v < 0 {
		return -v
	}
	return v
}

func findPermutation(nums []int64) []int64 {
	n := len(nums)
	full := (1 << n) - 1
	none := int64(math.MaxInt64)
	finish := make([]int64, (1<<n)*n)
	for i := range finish {
		finish[i] = none
	}
	for last := 0; last < n; last++ {
		finish[full*n+last] = abs64(int64(last) - nums[0])
	}
	for mask := full - 1; mask >= 1; mask-- {
		if mask&1 == 0 {
			continue
		}
		for last := 0; last < n; last++ {
			if (mask>>last)&1 == 0 {
				continue
			}
			least := none
			for next := 0; next < n; next++ {
				if (mask>>next)&1 == 0 {
					least = min(least, abs64(int64(last)-nums[next])+finish[(mask|(1<<next))*n+next])
				}
			}
			finish[mask*n+last] = least
		}
	}
	perm := []int64{0}
	mask := 1
	last := 0
	for mask != full {
		for next := 0; next < n; next++ {
			if (mask>>next)&1 == 0 && abs64(int64(last)-nums[next])+finish[(mask|(1<<next))*n+next] == finish[mask*n+last] {
				perm = append(perm, int64(next))
				mask |= 1 << next
				last = next
				break
			}
		}
	}
	return perm
}

var seed int64 = 3149

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func shuffled(n int) []int64 {
	out := make([]int64, n)
	for i := range out {
		out[i] = int64(i)
	}
	i := n
	for i > 1 {
		j := nextRandom() % int64(i)
		i--
		out[i], out[j] = out[j], out[i]
	}
	return out
}

func main() {
	cases := [][]int64{}
	for c := 0; c < 40; c++ {
		cases = append(cases, shuffled(14))
	}
	check := int64(0)
	for _, nums := range cases {
		for _, v := range findPermutation(nums) {
			check = (check*31 + v) % 1000000007
		}
	}
	fmt.Printf("40 permutations of 14: checksum %d\n", check)
}
